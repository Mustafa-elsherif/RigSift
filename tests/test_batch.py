import json
import unittest
from rig.batch import classify,validate
from rig.evidence import cycles,explain
from rig import ROOT


class Batch(unittest.TestCase):
    def setUp(self):
        self.payload=json.loads((ROOT/'docs/example.json').read_text())

    def test_released_model(self):
        result=classify(self.payload)
        for head,item in explain(min(cycles()))['heads'].items():
            self.assertEqual(result[head]['state'],item['estimate'])
            self.assertAlmostEqual(result[head]['confidence'],item['confidence'],places=4)

    def test_bad_samples(self):
        for bad in [float('nan'),True,None,1e12]:
            self.payload['PS1']['mean'][0]=bad
            with self.assertRaises(ValueError):
                validate(self.payload)

    def test_bad_spread(self):
        self.payload['TS1']['std'][5]=1
        with self.assertRaises(ValueError):
            validate(self.payload)
