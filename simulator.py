import numpy as np
import random

COMMON_PORTS = [80, 443, 22, 53, 8080, 3306, 5432, 6379]

FEATURE_NAMES = ["port", "is_common_port", "packet_size", "duration", "flag"]


def random_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


def generate_packet(anomaly=False):
    if anomaly:
        return {
            "ip":          random_ip(),
            "port":        random.randint(1024, 65535),
            "packet_size": random.randint(9000, 65535),
            "duration":    round(random.uniform(10.0, 60.0), 3),
            "flag":        random.randint(5, 15),
        }
    return {
        "ip":          random_ip(),
        "port":        random.choice(COMMON_PORTS),
        "packet_size": random.randint(64, 1500),
        "duration":    round(random.uniform(0.001, 1.0), 3),
        "flag":        random.randint(0, 3),
    }


def to_features(packets):
    return np.array([[
        p["port"],
        1 if p["port"] in COMMON_PORTS else 0,
        p["packet_size"],
        p["duration"],
        p["flag"],
    ] for p in packets], dtype=float)


def baseline_traffic(n_samples=2000):
    """Known-normal traffic only. This is what the detector is fitted on."""
    packets = [generate_packet(anomaly=False) for _ in range(n_samples)]
    return to_features(packets)


def simulate(n_samples=100, anomaly_rate=0.2):
    """Mixed traffic for evaluation. Returns features, IPs and ground-truth labels."""
    labels = [random.random() < anomaly_rate for _ in range(n_samples)]
    packets = [generate_packet(anomaly=a) for a in labels]
    return to_features(packets), [p["ip"] for p in packets], np.array(labels)
