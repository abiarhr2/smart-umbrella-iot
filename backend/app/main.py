from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from . import schemas, crud, models

# Create tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Umbrella IoT Backend")

# Dependency: returns a DB session per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST endpoint to receive sensor data
@app.post("/api/v1/events", response_model=schemas.SensorEventRead)
def ingest_event(payload: schemas.SensorEventCreate, db: Session = Depends(get_db)):
    event = crud.create_sensor_event(db, payload)
    return event

# GET endpoint to return recent events
@app.get("/api/v1/events/latest", response_model=list[schemas.SensorEventRead])
def read_latest_events(limit: int = 50, db: Session = Depends(get_db)):
    events = crud.get_latest_events(db, limit=limit)
    return events
