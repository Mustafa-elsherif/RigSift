"""Hold out entire joint operating states, irrespective of the stability flag."""
import numpy as np


def split(profile,seed=731):
    states, ids=np.unique(profile[:,:4],axis=0,return_inverse=True)
    order=np.random.default_rng(seed).permutation(len(states))
    cuts=np.split(order,[int(0.6*len(states)),int(0.8*len(states))])
    return [np.flatnonzero(np.isin(ids,c)) for c in cuts]


def labels(profile):
    from .schema import TARGETS
    return np.stack([[states.index(int(v)) for v in profile[:,j]]
                     for j,states in enumerate(TARGETS.values())],axis=1)
