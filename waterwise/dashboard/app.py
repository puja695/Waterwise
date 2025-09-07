import os
import requests
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

API = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="WaterWise Dashboard", layout="wide")

st.title("💧 WaterWise — Greywater Management (Software-only Demo)")


def safe_get(endpoint, params=None):
    """Safely call backend API and return JSON or empty dict."""
    try:
        r = requests.get(f"{API}{endpoint}", params=params, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.warning(f"⚠️ API {endpoint} failed: {e}")
        return {}


# --- Top Metrics ---
col1, col2, col3 = st.columns(3)
with col1:
    health = safe_get("/health")
    st.metric("Backend Status", health.get("status", "offline"))
    st.metric("Total Records", health.get("count", 0))

with col2:
    stats = safe_get("/stats")
    if isinstance(stats, dict):
        # ensure None values don’t break round()
        flow_mean = stats.get("flow_lps", {}).get("mean") or 0
        ph_mean = stats.get("ph", {}).get("mean") or 0
        st.metric("Avg Flow (lps)", round(flow_mean, 2))
        st.metric("Avg pH", round(ph_mean, 2))

with col3:
    st.write("⚠️ Live anomalies & forecasts below")

st.markdown("---")


# --- Readings ---
@st.cache_data(ttl=5)
def get_readings(limit=500):
    data = safe_get("/readings", params={"limit": limit})
    if isinstance(data, list) and data:
        return pd.DataFrame(data)
    return pd.DataFrame()


df = get_readings(600)
if df.empty:
    st.warning("No data yet. Wait a few seconds for the simulator to start sending readings.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])

# --- Charts ---
for col in ["flow_lps", "ph", "turbidity_ntu", "tank_level_pct", "rainfall_mm"]:
    if col in df.columns:
        st.subheader(f"Time Series — {col}")
        fig, ax = plt.subplots()
        ax.plot(df["timestamp"], df[col])
        ax.set_xlabel("time")
        ax.set_ylabel(col)
        st.pyplot(fig)

st.markdown("---")


# --- Anomalies ---
st.subheader("🔎 Anomalies (z-score > 2.5)")
anoms = safe_get("/anomalies")
if not anoms:
    st.info("No anomaly data yet.")
elif "message" in anoms:
    st.info(anoms["message"])
else:
    for k, idxs in anoms.items():
        st.write(f"**{k}** — {len(idxs)} anomalies")
        if idxs:
            st.write(", ".join(map(str, idxs[:10])) + (" ..." if len(idxs) > 10 else ""))


# --- Forecasts ---
st.subheader("📈 Simple Forecasts (next 12 steps)")
forecast = safe_get("/forecast")
if not forecast:
    st.info("No forecast data yet.")
elif "message" in forecast:
    st.info(forecast["message"])
else:
    for k, vals in forecast.items():
        if isinstance(vals, list) and vals:
            fig, ax = plt.subplots()
            ax.plot(range(len(vals)), vals)
            ax.set_xlabel("step")
            ax.set_ylabel(k)
            st.pyplot(fig)

st.caption("Simulated data for demo. Replace with real sensors or field connectors if available.")
