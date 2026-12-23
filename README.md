# Calibration Bins

A model predicting 80% probability should be right approximately 80% of the time across comparable predictions. This tool builds reliability-table-ready summaries from binary labels and probabilities.

```python
from calibration_bins import calibration

report = calibration([0, 1], [0.2, 0.9], bins=2)
print(report["brier_score"])
```

The included four-observation demonstration shows:

| Probability bin | Count | Mean probability | Observed positive rate |
|---|---:|---:|---:|
| [0, 0.5) | 2 | 0.25 | 0.0 |
| [0.5, 1] | 2 | 0.85 | 1.0 |

Its expected calibration error is 0.2 and Brier score about 0.065.

```bash
python calibration_bins.py
python -m unittest -v
```

The final bin includes probabilities equal to 1. Empty bins have null rates and contribute zero to weighted ECE. Brier score measures squared probability error; bins describe empirical agreement, not a probability's uncertainty by themselves.

Use out-of-sample probabilities in [0,1] and binary labels. Equal-width bins can conceal within-bin patterns, and small samples give unstable estimated rates. ECE depends on how many bins you choose. This is an evaluation tool, not an algorithm for adjusting the probabilities.

Python 3.10+; standard library only. MIT license.
