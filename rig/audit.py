"""Reject incomplete sensor panels and duplicate second keys before analysis."""
import json
import duckdb
from . import WORK,ROOT
from .schema import CHANNELS,N


def audit(path):
    with duckdb.connect(config={'threads':2}) as db:
        db.read_parquet(str(path)).create_view("signals")
        errors=db.execute("""
          SELECT count(*) FROM (
            SELECT cycle, sensor FROM signals GROUP BY cycle, sensor
            HAVING count(*)<>60 OR count(distinct second_id)<>60
                OR min(second_id)<>0 OR max(second_id)<>59
                OR count(level)<>60 OR count(spread)<>60
                OR min(spread)<0 OR NOT bool_and(isfinite(level) AND isfinite(spread))
          )
        """).fetchone()[0]
        if errors or db.execute("SELECT count(*) FROM signals").fetchone()[0]!=N*60*len(CHANNELS):
            raise ValueError("Incomplete cycle panels")
        if db.execute("""SELECT count(*) FROM (SELECT cycle FROM signals GROUP BY cycle
           HAVING count(distinct part)<>1 OR count(distinct sensor)<>14 OR cycle NOT BETWEEN 1 AND 2205)
           """).fetchone()[0]:
            raise ValueError("Cycle partition mismatch")
        rows=db.execute("""SELECT sensor, part, count(*), avg(level), stddev_pop(level)
                       FROM signals GROUP BY sensor,part ORDER BY sensor,part""").fetchall()
        if {(r[0],r[1]) for r in rows}!={(k,p) for k in CHANNELS for p in ['train','valid','test']}:
            raise ValueError("Unrecognized sensor or partition")
        return [dict(sensor=s,partition=p,seconds=n,mean=round(m,5),std=round(v,5)) for s,p,n,m,v in rows]


if __name__=='__main__':
    (ROOT/'docs/panels.json').write_text(json.dumps(audit(WORK/'signals.parquet'),indent=2)+'\n')
