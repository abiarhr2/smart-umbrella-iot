from pydantic import BaseModel
from datetime import datetime

# This defines the JSON we expect from the device/webhook
class SensorEventCreate(BaseModel):
    device_id: str
    temperature: float
    humidity: float
    distance_cm: float

# This defines what we return back to the client
class SensorEventRead(SensorEventCreate):
    id: int
    rain_flag: int | None = None
    created_at: datetime

    class Config:
        orm_mode = True   # Allows returning SQLAlchemy objects directly


