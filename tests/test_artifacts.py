import json
import unittest
import numpy as np
from rig import WEB,ROOT
from rig.evidence import cycles
from rig.metrics import metrics
from rig.schema import TARGETS


class Artifacts(unittest.TestCase):
    def test_scores_and_bounds(self):
        report=json.loads((WEB/'metrics.json').read_text())
        rows=list(cycles().values())
        self.assertEqual(len(rows),518)
        for i,key in enumerate(TARGETS):
            p=np.array([r['cnn'][i] for r in rows])
            y=np.array([r['truth'][i] for r in rows])
            self.assertTrue(((p>=0)&(p<=1)).all())
            np.testing.assert_allclose(p.sum(1),1,atol=1e-6)
            observed=metrics(y,p)
            for field in ['macro_f1','accuracy','confusion']:
                self.assertEqual(observed[field],report['heads'][key]['cnn'][field])

    def test_web_boundary(self):
        expected={'app.mjs','copy.mjs','linear.mjs','decisions.mjs','export.mjs','plot.mjs',
                  'style.css','index.html','linear.json','metrics.json','replay.json'}
        self.assertEqual({f.name for f in WEB.iterdir()},expected)
        for f in WEB.iterdir():
            self.assertFalse(f.is_symlink())
            self.assertLess(f.stat().st_size,3_000_000)
        self.assertIn("form-action 'none'",(WEB/'index.html').read_text())

    def test_warehouse_summary(self):
        panels=json.loads((ROOT/'docs/panels.json').read_text())
        self.assertEqual(len(panels),42)
        self.assertEqual(sum(r['seconds'] for r in panels),1852200)
