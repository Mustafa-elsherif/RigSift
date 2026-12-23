"""Export held-out model scores, display traces and exact linear input vectors."""
import json
import numpy as np
from . import WORK,WEB
from .schema import TARGETS,CHANNELS
from .splits import labels,split
from .features import extract,NAMES


def export():
    d=dict(np.load(WORK/'cycles.npz'))
    p=dict(np.load(WORK/'predictions.npz'))
    y=labels(d['profile'])
    _,_,ids=split(d['profile'])
    x=extract(d['x'],d['spread'])
    rows=[]
    for i,k in enumerate(ids):
        rows.append(dict(id=int(k+1),stable=bool(d['profile'][k,4]==0),
            truth=y[k].tolist(),cnn=[p[t][i].round(7).tolist() for t in TARGETS],
            features=x[k].tolist(),traces=d['x'][k,[0,6,7,9,13]].astype(float).round(3).tolist()))
    payload=dict(targets=TARGETS,features=NAMES,channels=list(CHANNELS),
                 traces=['PS1','EPS1','FS1','TS1','VS1'],cycles=rows)
    (WEB/'replay.json').write_text(json.dumps(payload,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    export()
