import json
import numpy as np
from scipy.special import softmax
from . import WORK,WEB
from .schema import TARGETS
from .network import CycleNet
from .splits import labels,split
from .infer import load,logits
from .features import extract
from .baselines import models,linear_parameters
from .calibration import temperature
from .metrics import metrics
from .resample import accuracy_interval


def evaluate():
    d=np.load(WORK/'cycles.npz')
    profile=d['profile']
    y=labels(profile)
    tr,val,test=split(profile)
    x=extract(d['x'],d['spread'])
    raw=logits(load(WORK),d['x'],d['spread'])
    report=dict(sizes=list(map(len,[tr,val,test])),heads={},
                parameters=sum(p.numel() for p in CycleNet().parameters()))
    params,probs={},{}
    for j,key in enumerate(TARGETS):
        rows=report['heads'][key]={}
        truth=y[test,j]
        for name,model in models().items():
            model.fit(x[tr],y[tr,j])
            p=model.predict_proba(x[test])
            rows[name]=metrics(truth,p)
            if name=='linear':
                params[key]=linear_parameters(model)
            if name=='trees':
                rows[name]['importance']=model.feature_importances_.round(6).tolist()
        t=temperature(raw[j][val],y[val,j])
        p=softmax(raw[j][test]/t,axis=1)
        rows['raw']=metrics(truth,softmax(raw[j][test],axis=1))
        rows['cnn']=metrics(truth,p)
        rows['cnn']['temperature']=t
        rows['cnn']['interval']=accuracy_interval(p.argmax(1)==truth,profile[test,:4])
        probs[key]=p
    (WEB/'metrics.json').write_text(json.dumps(report,indent=2)+'\n')
    (WEB/'linear.json').write_text(json.dumps(params,separators=(',',':'))+'\n')
    np.savez(WORK/'predictions.npz',**probs)


if __name__=='__main__':
    evaluate()
