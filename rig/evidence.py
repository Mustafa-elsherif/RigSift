"""Pure Python read-only access to the release evidence."""
import json
from functools import lru_cache
from . import WEB
from .schema import TARGETS


@lru_cache(maxsize=1)
def cycles():
    return {r['id']:r for r in json.loads((WEB/'replay.json').read_text())['cycles']}


def explain(cycle):
    if type(cycle) is not int or cycle not in cycles():
        raise ValueError("Choose a held-out cycle")
    row=cycles()[cycle]
    heads={}
    for j,(key,levels) in enumerate(TARGETS.items()):
        p=row['cnn'][j]
        heads[key]={"observed":levels[row['truth'][j]],"estimate":levels[p.index(max(p))],
                    "confidence":max(p)}
    return dict(cycle=cycle,stable=row['stable'],heads=heads,
                evidence=f"web/replay.json#cycle-{cycle}")


def benchmark(head):
    if head not in TARGETS:
        raise ValueError("Unknown component")
    data=json.loads((WEB/'metrics.json').read_text())['heads'][head]
    return {k:{name:v[name] for name in ('accuracy','macro_f1','ece')} for k,v in data.items()}
