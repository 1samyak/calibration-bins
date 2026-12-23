"""Equal-width binary probability calibration summaries."""
import json
import math


def calibration(labels, probabilities, bins=10):
    if type(bins) is not int or bins <= 0:
        raise ValueError("bins must be a positive integer")
    y, p = list(labels), [float(x) for x in probabilities]
    if not y or len(y) != len(p):
        raise ValueError("provide equally sized, nonempty inputs")
    if any(type(x) not in (int, bool) or x not in (0, 1) for x in y):
        raise ValueError("expected binary labels")
    if not all(math.isfinite(x) and 0 <= x <= 1 for x in p):
        raise ValueError("probabilities must lie in [0, 1]")
    counts, totals, positives = [0] * bins, [0.0] * bins, [0] * bins
    for label, prob in zip(y, p):
        index = min(int(prob * bins), bins - 1)
        counts[index] += 1
        totals[index] += prob
        positives[index] += label
    rows = []
    for i, count in enumerate(counts):
        confidence = totals[i] / count if count else None
        fraction_positive = positives[i] / count if count else None
        rows.append({
            "lower": i / bins, "upper": (i + 1) / bins,
            "count": count, "mean_probability": confidence,
            "observed_rate": fraction_positive,
            "absolute_gap": (
                abs(confidence - fraction_positive) if count else None
            ),
        })
    n = len(y)
    return {
        "bins": rows,
        "expected_calibration_error": math.fsum(
            row["count"] * row["absolute_gap"] / n
            for row in rows if row["count"]
        ),
        "brier_score": math.fsum((q - a) ** 2 for a, q in zip(y, p)) / n,
    }


if __name__ == "__main__":
    print(json.dumps(calibration([0, 0, 1, 1], [0.1, 0.4, 0.7, 1], bins=2), indent=2))
