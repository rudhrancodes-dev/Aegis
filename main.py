import memory
from detector import Detector
from simulator import baseline_traffic, simulate


def build_detector(n_baseline=2000, false_positive_rate=0.01):
    return Detector().fit(baseline_traffic(n_baseline), false_positive_rate)


def run_detection(detector, n_samples=100):
    """One verdict per packet, each carrying the score and IP of that same packet."""
    features, ips, _ = simulate(n_samples)
    scores = detector.score(features)
    alerts = scores > detector.threshold

    results = []
    for i, ip in enumerate(ips):
        seen_before = bool(alerts[i]) and memory.is_similar(features[i])
        if alerts[i]:
            memory.store(features[i])
        results.append({
            "ip": ip,
            "score": float(scores[i]),
            "status": "ALERT" if alerts[i] else "NORMAL",
            "seen_before": seen_before,
        })
    return results


if __name__ == "__main__":
    detector = build_detector()
    for r in run_detection(detector):
        if r["status"] == "ALERT":
            seen = "   (similar to an earlier alert)" if r["seen_before"] else ""
            print(f"ALERT   score={r['score']:.3f}   IP {r['ip']}{seen}")
