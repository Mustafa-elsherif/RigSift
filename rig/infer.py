import numpy as np
import torch
from safetensors.torch import load_file
from .network import CycleNet


def load(folder):
    model=CycleNet()
    model.load_state_dict(load_file(folder/'network.safetensors'))
    scale=np.load(folder/'scale.npz',allow_pickle=False)
    return model.eval(),scale['mu'],scale['sd']


@torch.inference_mode()
def logits(bundle,x,spread):
    model,mu,sd=bundle
    data=np.concatenate([x,spread],axis=1)
    if data.shape[1:]!=(28,60) or not np.isfinite(data).all() or (spread<0).any():
        raise ValueError('Expected valid physical channels and nonnegative spreads')
    return [out.numpy().astype(float) for out in model(torch.tensor((data-mu)/sd,dtype=torch.float32))]
