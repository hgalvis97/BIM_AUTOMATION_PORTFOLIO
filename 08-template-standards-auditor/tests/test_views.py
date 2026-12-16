import unittest
from types import SimpleNamespace as Obj

from test_contract import contract
from p08_views import extract_views, simple_rule, snapshot


class Views(unittest.TestCase):
    def setUp(self):
        self.db = Obj(View='template', ParameterFilterElement='filter',
                      ElementParameterFilter=Obj, FilterStringRule=Obj,
                      FilterStringEquals=Obj, ElementId=lambda v: Obj(Value=v),
                      BuiltInParameter=Obj(VIEW_DETAIL_LEVEL=-1, VIEW_SCALE=-2,
                                           ALL_MODEL_INSTANCE_COMMENTS=-3))

    def test_controls(self):
        ids = [Obj(Value=-1), Obj(Value=-2)]
        view = Obj(Name='Plan', IsTemplate=True, ViewType=Obj(ToString=lambda: 'FloorPlan'),
                   GetTemplateParameterIds=lambda: ids, Scale=100,
                   GetNonControlledTemplateParameterIds=lambda: ids[1:],
                   DetailLevel=Obj(ToString=lambda: 'Fine'))
        self.db.FilteredElementCollector = lambda doc: Obj(
            OfClass=lambda cls: [view] if cls == 'template' else [])
        data = snapshot('test')
        extract_views(self.db, None, data)
        contract.validate(data, True)
        self.assertEqual(data['templates'], [])
        self.assertEqual(data['errors'][0]['component_key'], 'Plan|FloorPlan')
        view.GetNonControlledTemplateParameterIds = lambda: []
        data = snapshot('test')
        extract_views(self.db, None, data)
        self.assertEqual(data['templates'][0]['properties']['scale'], 100)

    def test_direct_only(self):
        rule = Obj(GetRuleParameter=lambda: Obj(Value=-3), RuleString='Ext', GetEvaluator=Obj)
        wrapper = Obj(Inverted=False, GetRules=lambda: [rule])
        self.assertEqual(simple_rule(self.db, wrapper)['value'], 'Ext')
        wrapper.Inverted = True
        self.assertIsNone(simple_rule(self.db, wrapper))
        wrapper.Inverted = False
        wrapper.GetRules = lambda: [rule, rule]
        self.assertIsNone(simple_rule(self.db, wrapper))
        self.assertIsNone(simple_rule(self.db, None))
