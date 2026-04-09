from simulator import simulate
from detector import detect

def run_detection():
    data, ips = simulate()
    result = detect(data)
    status = "ALERT" if result else "NORMAL"
    ip = ips[0]
    return status, ip

if __name__ == "__main__":
    status, ip = run_detection()
    print(f"{status} → IP {ip}")
