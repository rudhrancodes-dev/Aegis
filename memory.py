import numpy as np

history = []

def store(data):
    history.append(data)
    if len(history) > 100:
        history.pop(0)

def is_similar(data, threshold=0.95):
    for past in history:
        if past.shape == data.shape:
            similarity = np.corrcoef(past.flatten(), data.flatten())[0, 1]
            if similarity >= threshold:
                return True
    return False
