from .evidence import cycles,explain
from .schema import TARGETS


def review(head,threshold=.8,limit=10):
    """Historic audit queue. No labels participate in ranking."""
    if head not in TARGETS or not 0<=threshold<=1 or type(limit) is not int or not 1<=limit<=50:
        raise ValueError("Invalid queue parameters")
    j=list(TARGETS).index(head)
    ranked=sorted((max(r["cnn"][j]),cid) for cid,r in cycles().items())
    selected=[cid for score,cid in ranked if score<threshold]
    return dict(count=len(selected),items=[dict(id=cid,**explain(cid)['heads'][head])
                                      for cid in selected[:limit]])
