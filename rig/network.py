"""Shared temporal encoder with four severity heads."""
import torch
from torch import nn
from .schema import TARGETS,CHANNELS


class CycleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder=nn.Sequential(
            nn.Conv1d(len(CHANNELS)*2,48,5,padding=2), nn.BatchNorm1d(48),nn.GELU(),
            nn.Conv1d(48,64,5,padding=2),nn.BatchNorm1d(64),nn.GELU(),
            nn.MaxPool1d(2), nn.Conv1d(64,64,3,padding=2,dilation=2),
            nn.BatchNorm1d(64),nn.GELU(),nn.AdaptiveAvgPool1d(5),
            nn.Flatten(),nn.Linear(320,96),nn.GELU(),nn.Dropout(.15))
        self.heads=nn.ModuleList(nn.Linear(96,len(s)) for s in TARGETS.values())

    def forward(self,x):
        h=self.encoder(x)
        return [head(h) for head in self.heads]


def normalize(x,train):
    center=x[train].mean((0,2),keepdims=True)
    scale=x[train].std((0,2),keepdims=True).clip(min=1e-5)
    return torch.tensor((x-center)/scale,dtype=torch.float32),center,scale
