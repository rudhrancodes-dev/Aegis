import numpy as np
import random

COMMON_PORTS = [80, 443, 22, 53, 8080, 3306, 5432, 6379]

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

def simulate(n_samples=100):
    packets = [
        generate_packet(anomaly=(random.random() < 0.2))
        for _ in range(n_samples)
    ]
    features = np.array([[
        p["port"],
        p["packet_size"],
        p["duration"],
        p["flag"],
        int(p["ip"].split(".")[0])
    ] for p in packets])
    ips = [p["ip"] for p in packets]
    return features, ips
