from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ReadingIn(BaseModel):
    timestamp: Optional[datetime] = None
    site_id: str = "demo-site-1"
    flow_lps: float = Field(..., ge=0)
    ph: float = Field(..., ge=0, le=14)
    turbidity_ntu: float = Field(..., ge=0)
    tank_level_pct: float = Field(..., ge=0, le=100)
    rainfall_mm: float = Field(..., ge=0)

class ReadingOut(ReadingIn):
    id: str
