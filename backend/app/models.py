from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from .database import Base

# SQLAlchemy model representing a table
class SensorEvent(Base):
    __tablename__ = "sensor_events"   # table name

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    distance_cm = Column(Float)
    rain_flag = Column(Integer, nullable=True)  # ML or rule-based prediction later
    created_at = Column(DateTime, default=datetime.utcnow, index=True)


