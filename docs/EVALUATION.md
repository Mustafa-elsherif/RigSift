# Reading the benchmark

The fixed seed 731 permutes 144 distinct four-component label tuples. We used 86 configurations for fitting (1,362 cycles), 29 for selection and calibration (325), and 29 for testing (518). All component classes occur in every partition. Grouping keeps repetitions of the same joint condition out of other splits. The split uses ground truth for grouping only. It cannot test transfer to another machine or future degradation.

The CNN has 67,070 parameters and consumes 28 sequences of length 60. AdamW minimizes the mean cross-entropy of four heads with a cosine learning rate schedule. Epoch 31 had the lowest validation loss in [35 epochs](history.json). We fitted one temperature per head to validation log loss. The same validation set supports both decisions. The reference models use training class frequencies, scaled logistic regression and Extra Trees on 126 features.

## Confidence is imperfect

| Component | CNN accuracy | 95% group bootstrap | ECE before | ECE after |
|---|---:|---:|---:|---:|
| Cooler | 97.49% | 95.91–100% | 2.54% | 2.24% |
| Valve | 95.56% | 86.49–99.34% | 1.81% | 2.04% |
| Pump | 93.24% | 79.93–98.33% | 2.80% | 4.59% |
| Accumulator | 67.76% | 58.26–87.97% | 15.65% | 4.06% |

The percentile intervals use 2,000 bootstrap resamples of entire test configurations. ECE measures the weighted absolute accuracy-confidence gap in ten equal-width bins. Calibration worsened test ECE for the valve and pump. Inspect [confusion matrices and log losses](../web/metrics.json) before comparing operating points. Each matrix uses true rows and predicted columns in [class order](DATA.md).

## Sensor sensitivity

Replacing both channels of one sensor with their training means gives the following worst observed macro F1 for each head.

| Component | Intact | Sensor replaced | Stress result |
|---|---:|---|---:|
| Cooler | 0.97281 | TS4 | 0.27963 |
| Valve | 0.92924 | EPS1 | 0.16915 |
| Pump | 0.87327 | FS1 | 0.13863 |
| Accumulator | 0.60856 | PS6 | 0.19902 |

These synthetic perturbations identify dependencies. They are not field outage estimates or causal diagnoses. The [full table](masking.json) includes all 14 perturbations.

## Review policy

The queue contains cycles whose maximum calibrated CNN probability is strictly below the threshold. A missed error is an incorrect estimate outside that queue. Retained accuracy is computed only outside it. Cards refer to the full 518 cycles for the selected component. Filtering narrows the evidence list and export. Error filtering uses known labels retrospectively. Threshold exploration on test data is descriptive and unsuitable for selecting a production policy.
