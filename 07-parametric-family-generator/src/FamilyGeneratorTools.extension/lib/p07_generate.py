"""Only three setters, only on newly created family types."""
from pyrevit import DB
from p07_files import working_copy
from p07_seed import COLUMNS, MAPPING, compare, inspect, measured, unique
from p07_transaction import atomic


class RollbackProbe(Exception):
    pass


def protected(manager):
    params = list(manager.Parameters)
    return [unique(params, name) for name in MAPPING['preserve_parameters']]


def retained_values(t, params):
    values = {}
    for p in params:
        if not t.HasValue(p):
            value = None
        elif p.StorageType == DB.StorageType.Double:
            value = t.AsDouble(p)
        elif p.StorageType == DB.StorageType.ElementId:
            # Normalize Revit Int64 for IronPython's JSON encoder.
            value = int(t.AsElementId(p).Value)
        else:
            raise ValueError('Unexpected storage for ' + p.Definition.Name)
        values[p.Definition.Name] = value
    return values


def snapshot(doc, types, dims):
    params = protected(doc.FamilyManager)
    return dict((name, dict(dimensions=measured(t, dims), retained=retained_values(t, params)))
                for name, t in types.items())


def verify(doc, log, rows):
    types, dims = inspect(doc, log, [r['type_name'] for r in rows])
    params = protected(doc.FamilyManager)
    original = log['original']
    for name, before in original.items():
        compare(measured(types[name], dims), before['dimensions'])
        if retained_values(types[name], params) != before['retained']:
            raise ValueError('Original toe or material changed: ' + name)
    actual = {}
    for row in rows:
        name = row['type_name']
        t = types[name]
        actual[name] = measured(t, dims)
        compare(actual[name], row)
        if retained_values(t, params) != original['36"']['retained']:
            raise ValueError('Unexpected toe or material on ' + name)
    return actual


def generate(doc, log, rows, probe=False):
    log['stage'] = 'seed'
    types, dims = inspect(doc, log)
    manager = doc.FamilyManager
    names = set(n.lower() for n in types)
    if not rows:
        raise ValueError('Empty batch')
    for row in rows:
        name = row['type_name']
        if (row['validation'] != 'ACCEPT' or not DB.NamingUtils.IsValidName(name)
                or name.lower() in names):
            raise ValueError('Invalid or conflicting type: ' + name)
        names.add(name.lower())
    log['original'] = snapshot(doc, types, dims)

    def create():
        for row in rows:
            log['stage'] = 'creating ' + row['type_name']
            manager.CurrentType = types['36"']
            current = manager.NewType(row['type_name'])
            if manager.CurrentType.Name != row['type_name']:
                raise RuntimeError('Unexpected current type')
            for col in COLUMNS:
                value = DB.UnitUtils.ConvertToInternalUnits(
                    float(row[col]), DB.UnitTypeId.Millimeters)
                manager.Set(dims[col], value)
            doc.Regenerate()
            row['in_transaction_mm'] = measured(current, dims)
            compare(row['in_transaction_mm'], row)
            if probe:
                raise RollbackProbe()
        log['stage'] = 'checking batch'
        verify(doc, log, rows)

    try:
        atomic(doc, 'P07 cabinet types', log, create)
    except RollbackProbe:
        if log['transaction'] != 'ROLLED_BACK':
            raise RuntimeError('Probe rollback not confirmed')
        verify(doc, log, [])
        log['stage'] = 'original inventory restored'
        return 'ROLLBACK_CHECKED'
    log['stage'] = 'post-commit'
    verify(doc, log, rows)
    return 'BATCH_CHECKED'


def trial(app, folder, log, rows, probe):
    with working_copy(app, folder, log['inputs']) as doc:
        return generate(doc, log, rows, probe)
