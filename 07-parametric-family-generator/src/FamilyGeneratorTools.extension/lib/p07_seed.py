"""Discover the built-ins on the hash-checked family, never by label alone."""
from pyrevit import DB
from p07_files import load, working_copy

COLUMNS = ('width_mm', 'height_mm', 'depth_mm')
MAPPING = load('config/seed_mapping.json')
PROJECT = load('config/project.json')


def warnings(doc, log):
    messages = [w.GetDescriptionText() for w in doc.GetWarnings()]
    if messages:
        log['warnings'].extend(messages)
        raise ValueError('Document warnings require review')


def unique(parameters, name):
    matches = [p for p in parameters if p.Definition.Name == name]
    if len(matches) != 1:
        raise ValueError('Expected exactly one parameter: ' + name)
    return matches[0]


def identify(manager, param, rule):
    name = rule['ui_name']
    if (param.IsInstance or param.IsReadOnly or param.IsReporting or
            param.IsDeterminedByFormula or param.Formula or
            param.StorageType != DB.StorageType.Double or
            not param.Definition.GetDataType().Equals(DB.SpecTypeId.Length)):
        raise ValueError(name + ' must be an editable, formula-free type Length')
    bip = param.Definition.BuiltInParameter
    if bip == DB.BuiltInParameter.INVALID or not DB.ParameterUtils.IsBuiltInParameter(param.Id):
        raise ValueError(name + ' is not built-in')
    forge = DB.ParameterUtils.GetParameterTypeId(bip)
    found = manager.GetParameter(forge)
    if (found is None or found.Id.Value != param.Id.Value or
            int(bip) != param.Id.Value or DB.LabelUtils.GetLabelFor(bip) != name or
            DB.ParameterUtils.GetBuiltInParameter(forge) != bip):
        raise ValueError(name + ' failed built-in identity round trip')
    if rule['stable_api_identifier'] not in (None, bip.ToString()):
        raise ValueError(name + ' differs from configured identifier')
    return dict(enum=bip.ToString(), id=int(bip), forge=forge.TypeId)


def inspect(doc, log, extra=()):
    if not doc.IsFamilyDocument or doc.IsReadOnly or (doc.IsModifiable and not extra):
        raise ValueError('Expected an idle writable family copy')
    if doc.OwnerFamily.FamilyCategory.Id.Value != int(DB.BuiltInCategory.OST_Casework):
        raise ValueError('Expected Casework')
    warnings(doc, log)
    manager = doc.FamilyManager
    types = dict((t.Name, t) for t in manager.Types)
    existing = MAPPING['existing_type_names']
    if set(types) != set(existing).union(extra) or len(types) != len(existing) + len(extra):
        raise ValueError('Unexpected type inventory: ' + ', '.join(sorted(types)))
    parameters = list(manager.Parameters)
    dims, identities = {}, {}
    for rule in MAPPING['parameters']:
        col = rule['csv_column']
        dims[col] = unique(parameters, rule['ui_name'])
        identities[col] = identify(manager, dims[col], rule)
    if len(set(v['id'] for v in identities.values())) != 3:
        raise ValueError('Ambiguous dimension IDs')
    if identities != log.setdefault('identifiers', identities):
        raise ValueError('Parameter identities changed')
    log['existing_types'] = existing
    baseline = measured(types['36"'], dims)
    compare(baseline, dict((c, MAPPING['baseline_mm'][c[:-3]]) for c in COLUMNS))
    log['baseline_mm'] = baseline
    return types, dims


def measured(family_type, dims):
    values = {}
    for col in COLUMNS:
        raw = family_type.AsDouble(dims[col])
        if raw is None:
            raise ValueError('Missing ' + col + ' on ' + family_type.Name)
        values[col] = DB.UnitUtils.ConvertFromInternalUnits(raw, DB.UnitTypeId.Millimeters)
    return values


def compare(values, requested):
    for col in COLUMNS:
        if not abs(values[col] - float(requested[col])) <= PROJECT['verification_tolerance_mm']:
            raise ValueError('%s: requested %s, measured %s' %
                             (col, requested[col], values[col]))


def preflight(app, folder, log):
    with working_copy(app, folder, log['inputs']) as doc:
        inspect(doc, log)
    return 'SEED_CHECKED'
