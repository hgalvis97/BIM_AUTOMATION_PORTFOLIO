"""One explicitly confirmed smoke test in an unsaved local level plan."""
import os

from pyrevit import DB
from p07_files import OUTPUTS, digest, load, read
from p07_output import FILENAME
from p07_seed import COLUMNS, MAPPING, compare, warnings
from p07_transaction import atomic


class NoReplacement(DB.IFamilyLoadOptions):
    def OnFamilyFound(self, familyInUse, overwriteParameterValues):
        return False

    def OnSharedFamilyFound(self, sharedFamily, familyInUse, source, overwriteParameterValues):
        return False


def source(path, hashes):
    folder = os.path.dirname(os.path.abspath(path))
    if (os.path.dirname(folder) != OUTPUTS or os.path.basename(path) != FILENAME):
        raise ValueError('Choose a run output under outputs/')
    record = load(os.path.join(folder, 'manifest.json'))
    if (record['status'] != 'VALUES_VERIFIED' or not record['inputs_unchanged']
            or record['inputs'] != hashes or record['output_sha256'] != digest(read(path))):
        raise ValueError('Unverified or changed output')
    configs = load('config/validated_configurations.json')['configurations']
    expected = dict((r['type_name'], r) for r in configs)
    if record['verified'] != len(expected) or set(r['type_name'] for r in record['rows']) != set(expected):
        raise ValueError('Placement requires the complete M00 sample')
    for row in record['rows']:
        compare(row['actual_mm'], expected[row['type_name']])
    return record, expected


def destination(doc, log=None, view=None):
    if view is None:
        view = doc.ActiveView
    checks = [
        ('IsFamilyDocument', bool(doc.IsFamilyDocument)),
        ('HasDocumentPath', bool(doc.PathName)),
        ('IsWorkshared', bool(doc.IsWorkshared)),
        ('IsReadOnly', bool(doc.IsReadOnly)),
        ('IsModifiable', bool(doc.IsModifiable)),
        ('NotFloorPlan', view is None or view.ViewType != DB.ViewType.FloorPlan),
    ]
    state = dict(checks)
    state.update(title=doc.Title, path=doc.PathName,
                 active_view_type=str(view.ViewType) if view else None)
    if log is not None:
        log['destination'] = state
    failed = [name for name, rejected in checks if rejected]
    if failed:
        raise ValueError('Placement preflight rejected document "%s": %s' %
                         (doc.Title, ', '.join(failed)))
    for family in DB.FilteredElementCollector(doc).OfClass(DB.Family):
        if family.Name.lower() == os.path.splitext(FILENAME)[0].lower():
            raise ValueError('P07_Cabinet already loaded. No replacement allowed.')
    level = view.GenLevel
    if level is None:
        raise ValueError('Missing floor plan level')
    return level


def load_new(doc, path):
    import clr
    result = clr.Reference[DB.Family]()
    if not doc.LoadFamily(path, NoReplacement(), result) or result.Value is None:
        raise RuntimeError('Load failed or conflict rejected')
    family = result.Value
    if (family.FamilyPlacementType != DB.FamilyPlacementType.OneLevelBased or
            family.FamilyCategory.Id.Value != int(DB.BuiltInCategory.OST_Casework)):
        raise ValueError('Expected unhosted one-level Casework')
    return family


def symbols_for(doc, family, record, expected):
    symbols = {}
    for element_id in family.GetFamilySymbolIds():
        symbol = doc.GetElement(element_id)
        name = DB.Element.Name.GetValue(symbol)
        symbols[name] = symbol
    if set(symbols) != set(MAPPING['existing_type_names']).union(expected):
        raise ValueError('Unexpected loaded symbol inventory')
    for name, row in expected.items():
        actual = {}
        for col in COLUMNS:
            identity = record['identifiers'][col]
            param = symbols[name].GetParameter(DB.ForgeTypeId(identity['forge']))
            if param is None or not param.HasValue or param.Id.Value != identity['id']:
                raise ValueError('Missing symbol dimension: ' + col)
            actual[col] = DB.UnitUtils.ConvertFromInternalUnits(
                param.AsDouble(), DB.UnitTypeId.Millimeters)
        compare(actual, row)
    return symbols


def place(doc, path, log, view=None):
    log['stage'] = 'placement preflight'
    record, expected = source(path, log['inputs'])
    level = destination(doc, log, view)
    warnings(doc, log)
    log.update(source_run=record['run_id'], source_sha256=record['output_sha256'],
               level=level.Name, placements={})

    def insert():
        log['stage'] = 'load'
        family = load_new(doc, path)
        doc.Regenerate()
        symbols = symbols_for(doc, family, record, expected)
        log['stage'] = 'placement'
        representatives = ('P07-MAN-02', 'P07-MAN-06', 'P07-MAN-07')
        for i, case in enumerate(representatives):
            name = next(n for n, r in expected.items() if r['case_id'] == case)
            symbol = symbols[name]
            if not symbol.IsActive:
                symbol.Activate()
                doc.Regenerate()
            x = DB.UnitUtils.ConvertToInternalUnits(2500.0 * i, DB.UnitTypeId.Millimeters)
            instance = doc.Create.NewFamilyInstance(
                DB.XYZ(x, 0.0, level.ProjectElevation), symbol, level,
                DB.Structure.StructuralType.NonStructural)
            doc.Regenerate()
            if instance is None or instance.Symbol.Id.Value != symbol.Id.Value:
                raise RuntimeError('Unexpected placement: ' + name)
            box = instance.get_BoundingBox(None)
            if box is None or any(getattr(box.Max, axis) <= getattr(box.Min, axis)
                                  for axis in ('X', 'Y', 'Z')):
                raise RuntimeError('No spatial extent: ' + name)
            log['placements'][name] = int(instance.Id.Value)
        warnings(doc, log)

    atomic(doc, 'P07 load and place sample', log, insert)
    log['stage'] = 'complete'
    return 'PLACED'
