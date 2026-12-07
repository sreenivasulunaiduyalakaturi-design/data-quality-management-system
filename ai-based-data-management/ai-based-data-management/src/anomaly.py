"""AI-based anomaly (outlier) detection using Isolation Forest."""
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(df: pd.DataFrame, contamination: float = 0.05) -> pd.DataFrame:
    """Return df with extra columns: is_anomaly (bool) and anomaly_score."""
    df = df.copy()
    num = df.select_dtypes(include=np.number)
    if num.shape[1] == 0 or len(df) < 10:
        df["is_anomaly"] = False
        df["anomaly_score"] = 0.0
        return df
    model = IsolationForest(contamination=contamination, random_state=42)
    labels = model.fit_predict(num)
    df["is_anomaly"] = labels == -1
    df["anomaly_score"] = (-model.score_samples(num)).round(4)  # higher = more unusual
    return df
