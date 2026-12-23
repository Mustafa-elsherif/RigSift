"""Publish one exact aggregate input with traceable provenance."""
import json
import numpy as np
from . import WORK,ROOT
from .schema import CHANNELS
from .evidence import cycles


if __name__=='__main__':
    d=dict(np.load(WORK/'cycles.npz'))
    index=min(cycles())-1
    row={name:dict(mean=d['x'][index,i].tolist(),std=d['spread'][index,i].tolist())
         for i,name in enumerate(CHANNELS)}
    (ROOT/'docs/example.json').write_text(json.dumps(row,indent=2)+'\n')
    print(index+1)
