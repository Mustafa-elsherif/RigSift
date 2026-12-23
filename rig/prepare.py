import numpy as np
from . import WORK
from .schema import N, SECONDS, CHANNELS, TARGETS
from .source import download, verified


def read_channel(stream, hz, n=N):
    for row in range(n):
        fields=stream.readline().split()
        if len(fields)!=SECONDS*hz:
            raise ValueError(f"Wrong width at cycle {row+1}")
        values=np.asarray(fields,dtype=np.float32)
        if not np.isfinite(values).all():
            raise ValueError("Invalid reading")
        yield values.reshape(SECONDS,hz)
    if stream.read(1):
        raise ValueError("Extra rows")


def prepare():
    with verified(download()) as z:
        profile=np.loadtxt(z.open("profile.txt"))
        if profile.shape!=(N,5) or not np.isin(profile[:,4],[0,1]).all():
            raise ValueError("Invalid profile")
        for i,states in enumerate(TARGETS.values()):
            if not np.isin(profile[:,i],states).all():
                raise ValueError("Invalid component condition")
        x=np.empty((N,len(CHANNELS),SECONDS),np.float32)
        spread=np.empty_like(x)
        for i,(key,hz) in enumerate(CHANNELS.items()):
            with z.open(key+".txt") as stream:
                for row,values in enumerate(read_channel(stream,hz)):
                    x[row,i]=values.mean(1)
                    spread[row,i]=values.std(1)
            print(key,hz,flush=True)
    np.savez_compressed(WORK/"cycles.npz", x=x,spread=spread,profile=profile.astype(int))


if __name__=="__main__":
    prepare()
