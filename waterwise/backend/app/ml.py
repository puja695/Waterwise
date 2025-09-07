from typing import Dict, Any
import pandas as pd
from .utils import moving_average_forecast, zscore_anomalies

def make_forecasts(df: pd.DataFrame) -> Dict[str, Any]:
    out = {}
    for col in ["flow_lps", "turbidity_ntu", "tank_level_pct", "rainfall_mm"]:
        out[col] = moving_average_forecast(df[col] if col in df else pd.Series([]), window=24, horizon=12)
    return out

def find_anomalies(df: pd.DataFrame) -> Dict[str, Any]:
    out = {}
    for col in ["flow_lps", "turbidity_ntu", "ph", "tank_level_pct"]:
        if col in df:
            idxs = zscore_anomalies(df[col], z=2.5)
            out[col] = [int(i) for i in idxs]
        else:
            out[col] = []
    return out
