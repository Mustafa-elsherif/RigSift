"""Classify one cycle of second-level summary readings from a strict JSON object."""
import json
import math
import numpy as np
from scipy.special import softmax
from . import ROOT,WEB
from .schema import CHANNELS,TARGETS
from .infer import logits,load


def validate(payload):
    if not isinstance(payload,dict) or set(payload)!=set(CHANNELS):
        raise ValueError("Supply all 14 sensor keys")
    rows=[]
    for name,hz in CHANNELS.items():
        pair=payload[name]
        if not isinstance(pair,dict) or set(pair)!={"mean","std"}:
            raise ValueError("Expected mean and std")
        for key in ("mean","std"):
            a=pair[key]
            if not isinstance(a,list) or len(a)!=60 or any(
                    type(i) not in (float,int) or abs(i)>1e6 or not math.isfinite(i) for i in a):
                raise ValueError("Expected 60 bounded numeric readings")
        if min(pair["std"])<0 or (hz==1 and any(pair["std"])):
            raise ValueError("Invalid standard deviations")
        rows.append([pair["mean"],pair["std"]])
    a=np.array(rows,dtype=np.float32)
    return a[None,:,0],a[None,:,1]


def classify(payload):
    values=validate(payload)
    scores=logits(load(ROOT/'model'),*values)
    metrics=json.loads((WEB/'metrics.json').read_text())['heads']
    results={}
    for key,raw in zip(TARGETS,scores,strict=True):
        p=softmax(raw[0]/metrics[key]['cnn']['temperature'])
        results[key]=dict(state=TARGETS[key][p.argmax()],confidence=round(float(p.max()),5))
    return results
