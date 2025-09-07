from datetime import datetime
from typing import List, Dict, Any
import pandas as pd
import numpy as np

def df_from_docs(docs: List[Dict[str, Any]]) -> pd.DataFrame:
    if not docs:
        return pd.DataFrame()
    df = pd.DataFrame(docs)
    if "_id" in df.columns:
        df["id"] = df["_id"].astype(str)
        df = df.drop(columns=["_id"])
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp")
    return df

def moving_average_forecast(series: pd.Series, window: int = 12, horizon: int = 12) -> List[float]:
    if series.empty:
        return []
    s = series.tail(max(window, 1))
    last_avg = float(s.mean())
    return [last_avg for _ in range(horizon)]

def zscore_anomalies(series: pd.Series, z: float = 2.5) -> List[int]:
    if series.empty:
        return []
    mu = series.mean()
    sigma = series.std(ddof=0) or 1e-9
    zs = (series - mu) / sigma
    return list(np.where(np.abs(zs) > z)[0])
