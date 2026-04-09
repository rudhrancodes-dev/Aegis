from sklearn.ensemble import IsolationForest

def detect(data):
    model = IsolationForest(contamination=0.1)
    preds = model.fit_predict(data)
    return -1 in preds
