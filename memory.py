import numpy as np

history = []
MAX_HISTORY = 100


def store(packet):
    history.append(np.asarray(packet, dtype=float))
    if len(history) > MAX_HISTORY:
        history.pop(0)


def is_similar(packet, tolerance=0.05):
    """True if a previously stored alert matches this one on every feature.

    Compared per feature and relative to the feature's own magnitude, so a 60-second
    duration and a 65535-byte packet are held to the same proportional tolerance.
    """
    packet = np.asarray(packet, dtype=float)
    scale = np.maximum(np.abs(packet), 1.0)
    return any(
        past.shape == packet.shape and np.all(np.abs(past - packet) / scale <= tolerance)
        for past in history
    )
