import unittest
import numpy as np
from rig.network import normalize


class Scaling(unittest.TestCase):
    def test_constant_sensor_and_future_outlier(self):
        x=np.ones((3,28,60),dtype=np.float32)
        x[2]=500
        data,mean,std=normalize(x,[0,1])
        self.assertEqual(mean.shape,(1,28,1))
        self.assertTrue((mean==1).all())
        self.assertTrue((std>0).all())
        self.assertTrue((data[:2]==0).all())
