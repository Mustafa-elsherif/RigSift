"""All physical sensors, without the three derived efficiency channels."""
CHANNELS = {**{f"PS{i}":100 for i in range(1,7)}, "EPS1":100, "FS1":10, "FS2":10,
            **{f"TS{i}":1 for i in range(1,5)}, "VS1":1}
N = 2205
SECONDS = 60
TARGETS = {"cooler":[100,20,3], "valve":[100,90,80,73], "pump":[0,1,2],
           "accumulator":[130,115,100,90]}
