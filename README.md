# RigSift

Follow a recorded CNN decision through a sensor trace and compare it with a linear model running in your browser.

**Which hydraulic test cycles should an engineer review first?**

[Open the lab](https://mustafa-elsherif.github.io/RigSift/) · [Measurements](docs/EVALUATION.md) · [CPU training and MCP](docs/RUNBOOK.md) · [Pilot inquiries](SERVICES.md)


![English dashboard showing the valve review workload and a pressure waveform](docs/images/live.png)

RigSift classifies the condition observed during a 60-second laboratory cycle. It cannot predict the date of a failure. It has no connection to equipment. The demo replays neural predictions for 518 held-out cycles and computes a second opinion with a trained logistic model in your browser.

## Three things to try

1. Select **Valve** and an 80% threshold. The replay sends 28 cycles for review while leaving 13 incorrect estimates outside the queue.
2. Switch to **Disagreement**. Inspect the pressure curve and the strongest terms in the linear model's first-versus-second logit gap.
3. Choose **Accumulator** and compare the benchmark rows. Export the filtered predictions as JSON.

## Results on unseen combinations

Macro F1 on 29 held-out combinations of component states. Bold marks the highest result per component.

![No single model wins everywhere. Macro F1 on 29 unseen combinations of faults.](docs/diagrams/results.webp)

| Component | Class prior | Logistic | Extra Trees | Temporal CNN |
|---|---:|---:|---:|---:|
| Cooler | 0.1115 | 0.9713 | **0.9830** | 0.9728 |
| Valve | 0.1902 | 0.8950 | 0.7449 | **0.9292** |
| Pump | 0.2546 | 0.9764 | **1.0000** | 0.8733 |
| Accumulator | 0.0761 | **0.7147** | 0.6432 | 0.6086 |

All data come from one experimental rig. The perfect pump score is specific to this split. The accumulator remains the most difficult component. Read the [stress tests and uncertainty analysis](docs/EVALUATION.md) before interpreting scores.

## Run locally

```sh
git clone https://github.com/Mustafa-elsherif/RigSift
cd RigSift
python -m rig --ask 'أداء الصمام'
python -m rig --ask 'cycle 211'
python -m http.server 8080 --bind 127.0.0.1 --directory web
```

Open [localhost](http://127.0.0.1:8080). The bundled evidence and browser require no training environment or API keys. Use the [runbook](docs/RUNBOOK.md) for live local CNN inference, retraining, DuckDB and the four read-only MCP tools.

## Engineering

![How it works. 95,917,500 readings: Streamed into one-second means and deviations. Audit: Missing steps, repeats and mixed-up splits. Temporal CNN: One encoder, four components. Calibration: For each component on its own (Unsure: sent for review). Review list: The cycles that an engineer should open first.](docs/diagrams/how-it-works.webp)

- Stream **95,917,500** physical readings into aligned means and within-second deviations.
- Audit **1,852,200** sensor-second records with DuckDB and Parquet. Check missing time steps, duplicates and split membership.
- Fit a multi-task PyTorch encoder and three baseline families. Select checkpoints by validation loss, then calibrate each classification head.
- Check browser predictions against Python confusion matrices and test real MCP requests and mobile interactions.

[Data and attribution](docs/DATA.md) · [Security](SECURITY.md) · [MIT code license](LICENSE)

By Mustafa ElSherif. Derived data from Helwig, Pignanelli and Schütze, [UCI Hydraulic Systems](https://doi.org/10.24432/C5CW21), CC BY 4.0.

## Image credit

Photograph · [Pumping station used for hydraulic tests](https://commons.wikimedia.org/wiki/File:Pumping_station_for_hydraulic_testing_%2801%29.jpg) by Georg Pik, [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en). Resized and cropped for display under the same terms. The photograph is illustrative and separate from the benchmark data.
