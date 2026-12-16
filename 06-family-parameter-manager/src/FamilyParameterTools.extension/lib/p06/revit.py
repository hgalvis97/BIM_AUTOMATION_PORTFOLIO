from __future__ import unicode_literals
from contextlib import contextmanager
import os
from Autodesk.Revit import DB
from .inputs import NAME, GUID, require
from .plan import Stop, Protected, conflict


def matching(manager):
    return [p for p in manager.Parameters if p.Definition.Name.lower() == NAME.lower()
            or (p.IsShared and str(p.GUID).lower() == GUID)]


def metadata(p):
    d = p.Definition
    return dict(name=d.Name, shared=p.IsShared, guid=str(p.GUID).lower() if p.IsShared else '',
                binding='instance' if p.IsInstance else 'type',
                text=d.GetDataType() == DB.SpecTypeId.String.Text and
                p.StorageType == DB.StorageType.String,
                identity=d.GetGroupTypeId() == DB.GroupTypeId.IdentityData,
                formula=p.IsDeterminedByFormula, writable=not p.IsReadOnly and
                not p.IsReporting)


def normalized(path):
    return os.path.normcase(os.path.abspath(path))


class Revit(object):
    def __init__(self, app):
        self.app = app
        require(app.VersionNumber == '2024', 'Revit 2024 required')

    @contextmanager
    def open(self, path):
        try:
            before = list(self.app.Documents)
            opened = [normalized(d.PathName) for d in before if d.PathName]
        except Exception:
            raise Stop('Cannot establish document ownership')
        if normalized(path) in opened:
            raise Protected()
        info = DB.BasicFileInfo.Extract(path)
        try:
            require(not info.IsSavedInLaterVersion and not info.IsWorkshared, 'Invalid RFA')
        finally:
            info.Dispose()
        try:
            doc = self.app.OpenDocumentFile(path)
        except Exception:
            try:
                changed = any(d not in before for d in self.app.Documents)
            except Exception:
                raise Stop('Cannot reconcile open documents')
            if changed:
                raise Stop('Open failed with uncertain document ownership')
            raise
        try:
            owned = (doc is not None and doc not in before and doc.PathName and
                     normalized(doc.PathName) == normalized(path))
        except Exception:
            owned = False
        if not owned:
            raise Stop('Uncertain document ownership')
        try:
            require(doc.IsFamilyDocument and not doc.IsReadOnly, 'Unavailable family')
            yield doc
        finally:
            try:
                if not doc.Close(False):
                    raise Stop('Close failed')
            except Exception:
                raise Stop('Check open documents before retrying')

    def inspect(self, doc):
        manager = doc.FamilyManager
        params = matching(manager)
        meta = [metadata(p) for p in params]
        readable = len(meta) == 1 and not conflict(meta[0])
        values = {}
        for t in manager.Types:
            require(t.Name not in values, 'Ambiguous type')
            values[t.Name] = t.AsString(params[0]) if readable and t.HasValue(params[0]) else None
        return meta, values

    def transaction(self, doc):
        return DB.Transaction(doc, 'Apply Portfolio_ContentCode')

    def add(self, doc):
        from .inputs import GROUP
        file = self.app.OpenSharedParameterFile()
        group = file.Groups.get_Item(GROUP)
        definition = group.Definitions.get_Item(NAME)
        require(isinstance(definition, DB.ExternalDefinition) and
                str(definition.GUID).lower() == GUID and definition.Name == NAME and
                definition.GetDataType() == DB.SpecTypeId.String.Text,
                'Invalid shared definition')
        p = doc.FamilyManager.AddParameter(definition, DB.GroupTypeId.IdentityData, False)
        require(not conflict(metadata(p)), 'Unexpected added parameter')

    def assign(self, doc, assignments):
        manager = doc.FamilyManager
        parameter, = matching(manager)
        require(not conflict(metadata(parameter)), 'Parameter changed')
        types = {t.Name: t for t in manager.Types}
        original = manager.CurrentType
        for name in sorted(assignments):
            manager.CurrentType = types[name]
            manager.Set(parameter, assignments[name])
        if original is not None:
            manager.CurrentType = original

    def save(self, doc, destination):
        options = DB.SaveAsOptions()
        try:
            options.OverwriteExistingFile = False
            doc.SaveAs(destination, options)
        finally:
            options.Dispose()
