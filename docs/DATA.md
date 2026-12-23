# Dataset and transformations

[Condition monitoring of hydraulic systems](https://doi.org/10.24432/C5CW21), Nikolai Helwig, Eliseo Pignanelli and Andreas Schütze, UCI Machine Learning Repository. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No endorsement is implied. The MIT code license does not replace the source terms.

Each row represents 60 seconds on one laboratory rig. PS1–PS6 measure pressure and EPS1 motor power at 100 Hz. FS1–FS2 measure flow at 10 Hz. TS1–TS4 measure temperature and VS1 vibration at 1 Hz. This gives 43,500 physical readings per cycle and 95,917,500 across 2,205 cycles. We exclude CE, CP and SE and never feed the separate stability label to the models.

The pipeline validates the archive, computes per-second means and population standard deviations, and derives 126 cycle descriptors. The browser shows five traces rounded to three decimals. Original row IDs start at one. Published JSON contains derived data, ground truth, calibration and predictions. Data are provided for reproducibility, without equipment identifiers or a claim of operational validity.

| Component | Class order from nominal to degraded |
|---|---|
| Cooler efficiency (%) | 100, 20, 3 |
| Valve switching (%) | 100, 90, 80, 73 |
| Pump leakage | 0 none, 1 weak, 2 severe |
| Accumulator pressure (bar) | 130, 115, 100, 90 |

Each custom input follows [cycle 211](example.json). Provide exactly 14 keys. Each contains mean and std arrays of length 60. The latter must be zero for 1 Hz channels. Units are bar, W, L/min, °C and mm/s respectively. Never supply labels or derived channels.
