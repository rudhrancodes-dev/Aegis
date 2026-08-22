"""Measure the detector against ground truth.

The simulator knows which packets it made anomalous, so detection quality is a number,
not an impression. Run this after any change to the model, the features or the threshold.
"""

from detector import Detector
from simulator import baseline_traffic, simulate


def evaluate(n_baseline=2000, n_eval=2000, anomaly_rate=0.2, false_positive_rate=0.01):
    detector = Detector().fit(baseline_traffic(n_baseline), false_positive_rate)
    features, _, labels = simulate(n_eval, anomaly_rate)
    preds = detector.predict(features)

    tp = int((preds & labels).sum())
    fp = int((preds & ~labels).sum())
    fn = int((~preds & labels).sum())
    tn = int((~preds & ~labels).sum())

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0

    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": precision, "recall": recall, "f1": f1,
            "threshold": detector.threshold}


if __name__ == "__main__":
    m = evaluate()
    print(f"threshold  {m['threshold']:.4f}  (calibrated on known-normal traffic)")
    print(f"TP {m['tp']}   FP {m['fp']}   FN {m['fn']}   TN {m['tn']}")
    print(f"precision  {m['precision']:.3f}")
    print(f"recall     {m['recall']:.3f}")
    print(f"f1         {m['f1']:.3f}")
