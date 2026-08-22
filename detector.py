import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


class Detector:
    """Isolation Forest fitted once on known-normal traffic, then queried per packet.

    The alert threshold is calibrated from the baseline rather than assumed: it is set
    at the (1 - false_positive_rate) quantile of the anomaly scores the model assigns
    to traffic it was told is normal. Everything scoring above that is an alert.
    """

    def __init__(self, n_estimators=200, random_state=0):
        self.model = IsolationForest(n_estimators=n_estimators, random_state=random_state)
        self.scaler = StandardScaler()
        self.threshold = None

    def fit(self, baseline, false_positive_rate=0.01):
        X = self.scaler.fit_transform(baseline)
        self.model.fit(X)
        self.threshold = float(np.quantile(self.score(baseline), 1 - false_positive_rate))
        return self

    def score(self, data):
        """Anomaly score per row. Higher means more anomalous."""
        if not hasattr(self.scaler, "mean_"):
            raise RuntimeError("fit() must be called before scoring")
        return -self.model.score_samples(self.scaler.transform(data))

    def predict(self, data):
        """Boolean alert per row."""
        if self.threshold is None:
            raise RuntimeError("fit() must be called before predicting")
        return self.score(data) > self.threshold
