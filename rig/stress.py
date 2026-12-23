"""Mask each physical channel with its training mean on fixed test cycles."""
import json
import numpy as np
from sklearn.metrics import f1_score
from . import WORK,ROOT
from .schema import TARGETS,CHANNELS
from .infer import load,logits
from .splits import labels,split


def sensitivity():
    d=dict(np.load(WORK/'cycles.npz'))
    ids=split(d['profile'])[2]
    y=labels(d['profile'])[ids]
    net=load(ROOT/'model')
    results={}
    for k,name in enumerate(['intact',*CHANNELS]):
        x,sd=d['x'][ids],d['spread'][ids]
        if k:
            x[:,k-1]=net[1][0,k-1,0]
            sd[:,k-1]=net[1][0,k-1+len(CHANNELS),0]
        raw=logits(net,x,sd)
        results[name]={head:round(float(f1_score(y[:,j],raw[j].argmax(1),average='macro')),5)
                       for j,head in enumerate(TARGETS)}
    return results


if __name__=='__main__':
    (ROOT/'docs/masking.json').write_text(json.dumps(sensitivity(),indent=2)+'\n')
