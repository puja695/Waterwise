import os, time, requests
from datetime import datetime, timezone

API = os.getenv("API_URL", "http://localhost:8000")
CITY = "Hyderabad,IN"


def fetch_weather():
    # Hyderabad coordinates
    lat, lon = 17.3850, 78.4867
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "hourly": "temperature_2m,relative_humidity_2m,precipitation"
    }
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    current = data.get("current_weather", {})
    humidity = data.get("hourly", {}).get("relative_humidity_2m", [None])[0]
    rain = data.get("hourly", {}).get("precipitation", [0])[0]

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sensor_id": "hyderabad-weather",
        "flow_lps": None,
        "ph": None,
        "turbidity_ntu": None,
        "tank_level_pct": None,
        "rainfall_mm": rain,
        "humidity": humidity,
        "temperature": current.get("temperature")
    }

def main():
    print(f"🌍 Fetching live weather for {CITY} and posting to backend")
    while True:
        try:
            reading = fetch_weather()
            res = requests.post(f"{API}/ingest", json=reading, timeout=10)
            if res.status_code != 200:
                print("❌ Ingest error:", res.status_code, res.text)
            else:
                print("✅ Posted:", reading)
        except Exception as e:
            print("❌ Error:", e)
        time.sleep(60)  # fetch every 1 min

if __name__ == "__main__":
    main()
