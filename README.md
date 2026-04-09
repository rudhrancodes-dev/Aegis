# Aegis — Neural Defense System

> A real-time network anomaly detection system powered by machine learning. Built for the curious, the paranoid, and the security-obsessed.

---

## What It Does

Aegis continuously monitors simulated network traffic and flags suspicious activity using an **Isolation Forest** model — the same class of algorithms used in enterprise-grade intrusion detection systems.

Every second, it:
- Generates realistic network packets (IP, port, packet size, duration, TCP flags)
- Injects random anomalies with a 1-in-5 probability
- Runs ML inference to classify traffic as **NORMAL** or **ALERT**
- Displays results in a live-updating dark UI with sound alerts

---

## Features

- **ML-powered detection** via scikit-learn's Isolation Forest (unsupervised, no labelled data needed)
- **Simulated network traffic** with realistic fields and injected anomalies
- **Live UI** built with Tkinter — dark theme, neon blue accents, scrolling log panel
- **Sound alert** on anomaly detection (macOS system beep)
- **Memory module** for similarity checking across past anomalies
- **Packaged as a macOS `.app`** via PyInstaller

---

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.11 |
| ML Model | Isolation Forest (scikit-learn) |
| UI | Tkinter |
| Data Simulation | NumPy + custom packet generator |
| Packaging | PyInstaller + create-dmg |

---

## Project Structure

```
Aegis/
├── main.py          # Entry point — orchestrates detection pipeline
├── detector.py      # Isolation Forest anomaly detection
├── simulator.py     # Network traffic + anomaly generator
├── memory.py        # Stores past anomalies, similarity check
├── ui.py            # Tkinter dark UI with live logs
└── requirements.txt
```

---

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run the UI
python3 ui.py

# Or run headless
python3 main.py
```

---

## What It Detects

| Anomaly Type | Signal |
|---|---|
| Port scans | Unusual/high port numbers |
| Packet floods | Oversized packet sizes (>9000 bytes) |
| Slow attacks | Abnormally long connection duration |
| Malformed traffic | Suspicious TCP flag combinations |

> Note: Aegis currently uses simulated traffic. Plug in a real packet capture source to use it for live network monitoring.

---

## Screenshots

> Dark UI — live logs, status indicator, neon accents.

*(Run `python3 ui.py` to see it in action)*

---

*Built by [@rudhrancodes-dev](https://github.com/rudhrancodes-dev) — turning coffee ☕ into secure code 🔐*
