# Calibration Bins

Assess whether binary classification probabilities agree with observed
positive rates. Produces a reliability-table-ready set of equal-width bins,
expected calibration error (ECE) and the Brier score.

## Usage (Python 3.10+)

    python calibration_bins.py
    python -m unittest -v

    from calibration_bins import calibration
    report = calibration([0, 1], [0.2, 0.9], bins=2)
    print(report["brier_score"])

Bins are left-inclusive/right-exclusive except the last bin includes 1.0.
Empty bins retain null rates and contribute zero to weighted ECE. Lower Brier
score means lower squared probability error; ECE describes empirical bin gaps.

## Limitations

Use out-of-sample probabilities. Bins can hide errors within bins and small
samples produce unstable rates; ECE depends on the bin count. This is a
diagnostic, not a calibration algorithm or uncertainty guarantee.

MIT License.
