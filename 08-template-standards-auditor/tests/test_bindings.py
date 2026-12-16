import unittest
from types import SimpleNamespace as Obj

from test_contract import contract
from p08_views import snapshot
from p08_bindings import extract_bindings


class Bindings(unittest.TestCase):
    def setUp(self):
        self.guid = 'aaaaaaaa-1111-2222-3333-444444444444'
        self.spec = Obj(TypeId='test', Equals=lambda v: v == 'text')
        self.db = Obj(ParameterElement=object, SharedParameterElement=Obj,
                      TypeBinding=list, InstanceBinding=Obj,
                      SpecTypeId=Obj(String=Obj(Text='text')))
        self.binding = Obj(Categories=[Obj(BuiltInCategory=Obj(ToString=lambda: 'OST_Walls'))])
        steps = iter([True, False])
        iterator = Obj(Reset=lambda: None, MoveNext=lambda: next(steps),
                       Key=Obj(Name='Status', Id=1, GetDataType=lambda: self.spec),
                       Current=self.binding)
        self.doc = Obj(ParameterBindings=Obj(ForwardIterator=lambda: iterator),
                       GetElement=lambda i: Obj(GuidValue=Obj(ToString=lambda fmt: self.guid.upper())))
        self.data = snapshot('sample')

    def read(self):
        extract_bindings(self.db, self.doc, self.data)
        contract.validate(self.data, True)
        return self.data['project_parameters']

    def test_shared(self):
        self.assertEqual(self.read(), [dict(key=self.guid, guid=self.guid, name='Status',
                                            categories=['OST_Walls'], binding='instance',
                                            data_type='text')])

    def test_nonshared(self):
        self.doc.GetElement = lambda i: object()
        self.assertEqual(self.read(), [])

    def test_other_spec(self):
        self.spec.Equals = lambda v: False
        self.assertEqual(self.read()[0]['data_type'], 'revit:test')

    def test_unknown_spec(self):
        self.spec.TypeId = ''
        self.assertEqual(self.read(), [])
        self.assertEqual(self.data['errors'][0]['component_key'], self.guid)
