from sqlalchemy.orm import Session
from . import models, schemas
from pathlib import Path
import pickle
import numpy as np

# Load trained rain prediction model
MODEL_PATH = Path(__file__).resolve().parent / "rain_model.pkl"

with open(MODEL_PATH, "rb") as f:
    rain_model = pickle.load(f)

def predict_rain(humidity: float, temperature: float) -> int:
    # Simple ML heuristic
    if humidity > 70 and temperature < 22:
        return 1
    return 0

def predict_rain_probability(humidity: float, temperature: float) -> int:
    # Humidity factor (0 to 1)
    humidity_score = humidity / 100.0

    # Temperature factor: cooler temps increase rain chance
    if temperature < 12:
        temp_score = 1.0
    elif temperature < 18:
        temp_score = 0.8
    elif temperature < 22:
        temp_score = 0.5
    else:
        temp_score = 0.2

    # Combine both factors
    probability = humidity_score * temp_score * 100
    
    # Keep probability between 0 and 100
    return int(min(max(probability, 0), 100))

def create_sensor_event(db: Session, event: schemas.SensorEventCreate) -> models.SensorEvent:
    rain_flag = predict_rain_probability(event.humidity, event.temperature)
    # ML rain probability using RandomForest (0–100)
    features = np.array([[event.humidity, event.temperature]])
    prob_rain = rain_model.predict_proba(features)[0][1]  # Probability of class=1
    rain_flag = int(prob_rain * 100)


    db_event = models.SensorEvent(
        device_id=event.device_id,
        temperature=event.temperature,
        humidity=event.humidity,
        distance_cm=event.distance_cm,
        rain_flag=rain_flag,
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def get_latest_events(db: Session, limit: int = 50):
    return (
        db.query(models.SensorEvent)
        .order_by(models.SensorEvent.created_at.desc())
        .limit(limit)
        .all()
    )
