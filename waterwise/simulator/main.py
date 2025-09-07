import os, time, random
from datetime import datetime, timezone
import requests
import numpy as np

API = os.getenv("API_URL", "http://localhost:8000")
RATE = float(os.getenv("SIMULATOR_RATE_SECONDS", "3"))

def bounded(val, lo, hi):
    return max(lo, min(hi, val))

def generate_reading():
    flow = bounded(random.gauss(2.5, 0.7), 0, 8)          # liters/sec
    ph = bounded(random.gauss(7.0, 0.4), 5.5, 8.5)        # near neutral
    turb = bounded(abs(random.gauss(25, 10)), 0, 300)     # NTU
    tank = bounded(random.gauss(60, 15), 0, 100)          # percent
    rain = bounded(abs(random.gauss(1.2, 1.0)), 0, 30)    # mm

    # inject occasional anomalies
    if random.random() < 0.05:
        turb = turb * 2 + 50
    if random.random() < 0.03:
        ph = ph + random.choice([-1.5, 1.5])

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sensor_id": "demo-site-1",
        "flow_lps": round(flow, 3),
        "ph": round(ph, 2),
        "turbidity_ntu": round(turb, 2),
        "tank_level_pct": round(tank, 2),
        "rainfall_mm": round(rain, 2)
    }

def main():
    print(f"Simulator posting to {API}/ingest every {RATE}s")
    while True:
        r = generate_reading()
        try:
            res = requests.post(f"{API}/ingest", json=r, timeout=5)
            if res.status_code != 200:
                print("Ingest error:", res.status_code, res.text)
        except Exception as e:
            print("Error:", e)
        time.sleep(RATE)

if __name__ == "__main__":
    main()
