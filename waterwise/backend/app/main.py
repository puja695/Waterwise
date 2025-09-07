from fastapi import FastAPI, Query
import aiosqlite
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

app = FastAPI()
DB_FILE = "readings.db"

class Reading(BaseModel):
    timestamp: datetime
    sensor_id: str
    flow_lps: Optional[float] = None
    ph: Optional[float] = None
    turbidity_ntu: Optional[float] = None
    tank_level_pct: Optional[float] = None
    rainfall_mm: Optional[float] = None
    temperature: Optional[float] = None   # extra for weather
    humidity: Optional[float] = None      # extra for weather

async def init_db():
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                sensor_id TEXT,
                flow_lps REAL,
                ph REAL,
                turbidity_ntu REAL,
                tank_level_pct REAL,
                rainfall_mm REAL,
                temperature REAL,
                humidity REAL
            )
        """)
        await db.commit()

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/health")
async def health():
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute("SELECT COUNT(*) FROM readings") as cursor:
            row = await cursor.fetchone()
    return {"status": "ok", "count": row[0]}

@app.post("/ingest")
async def ingest(reading: Reading):
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("""
            INSERT INTO readings (
                timestamp, sensor_id, flow_lps, ph, turbidity_ntu, tank_level_pct,
                rainfall_mm, temperature, humidity
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            reading.timestamp.isoformat(),
            reading.sensor_id,
            reading.flow_lps,
            reading.ph,
            reading.turbidity_ntu,
            reading.tank_level_pct,
            reading.rainfall_mm,
            reading.temperature,
            reading.humidity
        ))
        await db.commit()
    return {"status": "ok"}

@app.get("/readings")
async def get_readings(limit: int = Query(500, ge=1, le=1000)):
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute(
            "SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,)
        ) as cursor:
            rows = await cursor.fetchall()
    return [
        {
            "id": r[0],
            "timestamp": r[1],
            "sensor_id": r[2],
            "flow_lps": r[3],
            "ph": r[4],
            "turbidity_ntu": r[5],
            "tank_level_pct": r[6],
            "rainfall_mm": r[7],
            "temperature": r[8],
            "humidity": r[9],
        } for r in rows
    ]

@app.get("/stats")
async def stats():
    async with aiosqlite.connect(DB_FILE) as db:
        query = """
            SELECT 
                AVG(flow_lps), 
                AVG(ph), 
                AVG(turbidity_ntu), 
                AVG(tank_level_pct), 
                AVG(rainfall_mm),
                AVG(temperature),
                AVG(humidity)
            FROM readings
        """
        async with db.execute(query) as cursor:
            row = await cursor.fetchone()
    return {
        "flow_lps": {"mean": row[0]},
        "ph": {"mean": row[1]},
        "turbidity_ntu": {"mean": row[2]},
        "tank_level_pct": {"mean": row[3]},
        "rainfall_mm": {"mean": row[4]},
        "temperature": {"mean": row[5]},
        "humidity": {"mean": row[6]},
    }

