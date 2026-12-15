from datetime import datetime, timezone
from typing import List
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title='MediSense IoT API', version='1.0.0')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])

class Reading(BaseModel):
    device_id: str = Field(min_length=2, max_length=50)
    heart_rate: float = Field(ge=20, le=250)
    spo2: float = Field(ge=50, le=100)
    temperature: float = Field(ge=25, le=45)
    timestamp: datetime | None = None

readings: List[dict] = []

def status_for(r: Reading):
    alerts = []
    if r.heart_rate < 50 or r.heart_rate > 120: alerts.append('heart_rate')
    if r.spo2 < 94: alerts.append('low_spo2')
    if r.temperature > 38.0: alerts.append('high_temperature')
    return {'state': 'ALERT' if alerts else 'NORMAL', 'alerts': alerts}

@app.get('/health')
def health(): return {'status': 'ok'}

@app.post('/readings')
def add_reading(r: Reading):
    item = r.model_dump()
    item['timestamp'] = (r.timestamp or datetime.now(timezone.utc)).isoformat()
    item.update(status_for(r))
    readings.append(item)
    del readings[:-200]
    return item

@app.get('/readings')
def get_readings(limit: int = 30):
    return readings[-max(1, min(limit, 200)):]
