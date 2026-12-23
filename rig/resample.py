import numpy as np


def accuracy_interval(correct,groups,rounds=2000):
    _,ids=np.unique(groups,axis=0,return_inverse=True)
    counts=np.bincount(ids)
    hits=np.bincount(ids,weights=correct)
    samples=np.random.default_rng(731).integers(len(counts),size=(rounds,len(counts)))
    means=hits[samples].sum(1)/counts[samples].sum(1)
    return np.quantile(means,[.025,.975]).round(5).tolist()
