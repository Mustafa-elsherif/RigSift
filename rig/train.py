from copy import deepcopy
import json
import numpy as np
import torch
from torch.nn.functional import cross_entropy
from safetensors.torch import save_file
from .network import CycleNet,normalize
from .splits import labels,split
from . import WORK


def train(epochs=35):
    torch.manual_seed(731)
    torch.set_num_threads(2)
    d=np.load(WORK/'cycles.npz')
    tr,val,_=split(d['profile'])
    y=torch.tensor(labels(d['profile']))
    x,mu,sd=normalize(np.concatenate([d['x'],d['spread']],1),tr)
    model=CycleNet()
    opt=torch.optim.AdamW(model.parameters(),lr=.002)
    schedule=torch.optim.lr_scheduler.CosineAnnealingLR(opt,epochs)
    best=float('inf')
    history=[]
    def loss(ids):
        return torch.stack([cross_entropy(p,y[ids,j]) for j,p in enumerate(model(x[ids]))]).mean()
    for epoch in range(epochs):
        model.train()
        total=0
        for ids in torch.tensor(tr)[torch.randperm(len(tr))].split(64):
            opt.zero_grad()
            batch=loss(ids)
            batch.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),1)
            opt.step()
            total+=batch.item()*len(ids)
        model.eval()
        with torch.no_grad():
            score=loss(val).item()
        history.append(dict(epoch=epoch+1,train=round(total/len(tr),6),validation=round(score,6)))
        if score<best:
            best=score
            state=deepcopy(model.state_dict())
            chosen=epoch+1
        schedule.step()
    save_file(state,WORK/'network.safetensors')
    np.savez(WORK/'scale.npz',mu=mu,sd=sd)
    (WORK/'history.json').write_text(json.dumps(dict(selected=chosen,epochs=history),indent=2)+'\n')
    print(chosen,best)


if __name__=='__main__':
    train()
