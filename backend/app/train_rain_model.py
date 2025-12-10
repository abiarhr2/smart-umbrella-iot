from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Locate training CSV in same folder
BASE_DIR = Path(__file__).resolve().parent
data_path = BASE_DIR / "training_data.csv"

# Load training data
df = pd.read_csv(data_path)

# Features and target
X = df[["humidity", "temperature"]]
y = df["rain"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

print("Train accuracy:", model.score(X_train, y_train))
print("Test  accuracy:", model.score(X_test, y_test))

# Save model
model_path = BASE_DIR / "rain_model.pkl"
with open(model_path, "wb") as f:
    pickle.dump(model, f)

print(f"Saved model to {model_path}")
