import numpy as np
from .schema import CHANNELS

STATS=["mean","std","min","max","slope","roughness","within","early","late"]
NAMES=[k+"_"+s for s in STATS for k in CHANNELS]


def extract(x,spread):
    t=np.arange(x.shape[-1],dtype=float)
    t-=t.mean()
    return np.concatenate([x.mean(2),x.std(2),x.min(2),x.max(2),
        x@(t/(t@t)),abs(np.diff(x,axis=2)).mean(2),spread.mean(2),
        x[:,:,:10].mean(2),x[:,:,-10:].mean(2)],axis=1)
