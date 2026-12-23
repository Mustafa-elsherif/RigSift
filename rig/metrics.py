import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, log_loss


def metrics(y,p):
    pred=p.argmax(1)
    classes=np.arange(p.shape[1])
    good=pred==y
    conf=p.max(1)
    bins=np.minimum((conf*10).astype(int),9)
    ece=sum(abs((conf-good)[bins==b].sum()) for b in range(10))/len(y)
    return dict(accuracy=round(float(good.mean()),5),
                macro_f1=round(float(f1_score(y,pred,labels=classes,average='macro',zero_division=0)),5),
                log_loss=round(float(log_loss(y,p,labels=classes)),5),ece=round(float(ece),5),
                confusion=confusion_matrix(y,pred,labels=classes).tolist())
