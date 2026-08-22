# Aegis — Neural Defense System

> A real-time network anomaly detection system powered by machine learning. Built for the curious, the paranoid, and the security-obsessed.

---

## What It Does

Aegis learns what normal traffic looks like, then flags packets that depart from it &mdash;
using an **Isolation Forest**, an unsupervised model that needs no labelled attack data.

The model is fitted **once**, at startup, on a baseline of known-normal traffic. The alert
threshold is then *calibrated* from that same baseline: it sits at the 99th percentile of the
anomaly scores the model gives traffic it was told is normal. So the false-positive rate is a
design choice you set, not a number you hope for.

After that, every packet gets its own score and its own verdict &mdash; and an alert names the
IP of the packet that actually triggered it.

### Measured performance

Against ground truth from `simulator.py` (2,000 baseline packets, 2,000 evaluation packets,
20% anomalous):

| Metric | Value |
|---|---|
| Precision | 0.970 |
| Recall | 1.000 |
| F1 | 0.985 |
| False positives on clean traffic | 1.33% (target 1.00%) |

Reproduce with `python3 evaluate.py`. The false-positive rate slightly overshoots its target
because the threshold is calibrated on one baseline sample and measured on fresh draws.

---

## Features

- **Unsupervised detection** via scikit-learn's Isolation Forest &mdash; no labelled attack corpus required
- **Fit once, score continuously** &mdash; the model is trained at startup, not rebuilt per batch
- **Threshold calibrated from the baseline**, so the false-positive rate is explicit and tunable
- **Per-packet verdicts** with an anomaly score, and correct IP attribution on every alert
- **Alert memory** &mdash; repeat alerts matching an earlier one are marked, so identical noise is visible as noise
- **Measurable** &mdash; `evaluate.py` reports precision, recall and F1 against ground truth
- **Live UI** built with Tkinter &mdash; dark theme, scrolling log panel, sound alert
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
├── main.py          # Entry point — builds the detector, returns per-packet verdicts
├── detector.py      # Isolation Forest: fit on baseline, calibrate threshold, score packets
├── simulator.py     # Traffic generator — emits features, IPs and ground-truth labels
├── evaluate.py      # Precision / recall / F1 against ground truth
├── memory.py        # Recent alerts, per-feature similarity check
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

# Measure detection quality
python3 evaluate.py
```

---

## What It Detects

| Anomaly Type | Signal |
|---|---|
| Port scans | Unusual/high port numbers |
| Packet floods | Oversized packet sizes (>9000 bytes) |
| Slow attacks | Abnormally long connection duration |
| Malformed traffic | Suspicious TCP flag combinations |

> **On the traffic source.** Aegis is evaluated against its own simulator, so the numbers above
> measure the pipeline, not real-world performance &mdash; synthetic anomalies are cleanly separable
> in a way real intrusions are not. Validating against a labelled capture such as CICIDS2017 or
> UNSW-NB15 is the next step, and the interface for it is `simulator.to_features`.

---

## Screenshots

> Dark UI — live logs, status indicator, neon accents.

*(Run `python3 ui.py` to see it in action)*

---

*Built by [@rudhrancodes-dev](https://github.com/rudhrancodes-dev) — turning coffee ☕ into secure code 🔐*
