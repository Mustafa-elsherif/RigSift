"""Materialize second-level aggregates in a local DuckDB session."""
import duckdb
import numpy as np
from . import WORK
from .schema import CHANNELS
from .splits import split


def build():
    d=dict(np.load(WORK/'cycles.npz'))
    partitions=np.empty(len(d['x']),dtype='U5')
    for name,idx in zip(['train','valid','test'],split(d['profile']),strict=True):
        partitions[idx]=name
    with duckdb.connect(config={'memory_limit':'256MB','threads':2}) as db:
        db.execute('CREATE TABLE signals(cycle INTEGER, second_id INTEGER, sensor VARCHAR, part VARCHAR, level FLOAT, spread FLOAT)')
        for j,key in enumerate(CHANNELS):
            block=dict(cycle=np.repeat(np.arange(len(partitions))+1,60),
                second_id=np.tile(np.arange(60),len(partitions)),sensor=np.repeat(key,len(partitions)*60),
                part=np.repeat(partitions,60),level=d['x'][:,j].flatten(),spread=d['spread'][:,j].flatten())
            db.register('batch',block)
            db.execute('INSERT INTO signals SELECT * FROM batch')
            db.unregister('batch')
        db.execute('COPY signals TO ? (FORMAT PARQUET, COMPRESSION ZSTD)',[str(WORK/'signals.parquet')])
        print(db.execute('SELECT part,count(*),count(DISTINCT cycle) FROM signals GROUP BY part').fetchall())


if __name__=='__main__':
    build()
