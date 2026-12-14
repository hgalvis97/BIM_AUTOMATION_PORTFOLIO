"""Check selected RevitAPI.xml signatures without loading any Autodesk DLL."""
import sys
import xml.etree.ElementTree as ET

# Short type names are expanded to the Autodesk.Revit.DB namespace.
db = 'Autodesk.Revit.DB.'
members = {member.attrib['name'] for member in ET.parse(sys.argv[1]).iter('member')}
required = set()
for cls, names in {
    'FamilyParameter': 'Definition Id IsInstance IsReadOnly IsReporting IsDeterminedByFormula Formula StorageType',
    'FamilyManager': 'Parameters Types CurrentType',
    'InternalDefinition': 'BuiltInParameter',
    'Family': 'FamilyCategory FamilyPlacementType',
    'Document': 'OwnerFamily FamilyManager IsFamilyDocument IsReadOnly IsModifiable',
    'ElementId': 'Value',
    'UnitTypeId': 'Millimeters',
    'SpecTypeId': 'Length',
    'Level': 'ProjectElevation',
    'View': 'GenLevel',
    'SaveAsOptions': 'OverwriteExistingFile',
}.items():
    required.update('P:' + db + cls + '.' + name for name in names.split())

for entry in """
Definition.GetDataType
ParameterUtils.IsBuiltInParameter(ElementId)
ParameterUtils.GetParameterTypeId(BuiltInParameter)
ParameterUtils.GetBuiltInParameter(ForgeTypeId)
LabelUtils.GetLabelFor(BuiltInParameter)
NamingUtils.IsValidName(System.String)
FamilyManager.GetParameter(ForgeTypeId)
FamilyManager.NewType(System.String)
FamilyManager.Set(FamilyParameter,System.Double)
FamilyType.AsDouble(FamilyParameter)
FamilyType.AsElementId(FamilyParameter)
FamilyType.HasValue(FamilyParameter)
UnitUtils.ConvertToInternalUnits(System.Double,ForgeTypeId)
UnitUtils.ConvertFromInternalUnits(System.Double,ForgeTypeId)
Transaction.Start
Transaction.Commit
Transaction.RollBack
FailureHandlingOptions.SetFailuresPreprocessor(IFailuresPreprocessor)
FailureHandlingOptions.SetClearAfterRollback(System.Boolean)
FailureHandlingOptions.SetForcedModalHandling(System.Boolean)
Document.Regenerate
Document.GetWarnings
Document.SaveAs(System.String,SaveAsOptions)
Document.Close(System.Boolean)
Document.LoadFamily(System.String,IFamilyLoadOptions,Family@)
Element.GetParameter(ForgeTypeId)
Family.GetFamilySymbolIds
FamilySymbol.Activate
""".split():
    method, _, args = entry.partition('(')
    suffix = ''
    if args:
        full = [a if a.startswith('System.') else db + a for a in args[:-1].split(',')]
        suffix = '(' + ','.join(full) + ')'
    required.add('M:' + db + method + suffix)
required.add('M:Autodesk.Revit.ApplicationServices.Application.OpenDocumentFile(System.String)')
required.add('M:Autodesk.Revit.Creation.ItemFactoryBase.NewFamilyInstance(' +
             ','.join(db + t for t in ['XYZ', 'FamilySymbol', 'Level', 'Structure.StructuralType']) + ')')
missing = required - members
if missing:
    sys.exit('Missing signatures: ' + str(sorted(missing)))
print('%d Revit API signatures present' % len(required))
