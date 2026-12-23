import unittest
import numpy as np
from itertools import product
from rig.schema import TARGETS
from rig.splits import split,labels


class Groups(unittest.TestCase):
    def test_no_state_crosses_a_boundary(self):
        p=np.array(list(product(*TARGETS.values(),[0,1])))
        tr,va,te=split(p)
        self.assertEqual([len(i) for i in (tr,va,te)],[172,58,58])
        self.assertEqual(len(set(np.concatenate([tr,va,te]))),len(p))
        for ids in tr,va,te:
            self.assertEqual(len(np.unique(p[ids,:4],axis=0))*2,len(ids))
        self.assertEqual(labels(p)[0].tolist(),[0,0,0,0])
