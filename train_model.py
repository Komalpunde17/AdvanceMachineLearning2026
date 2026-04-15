import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import joblib

# Load dataset
df = pd.read_csv("fitness_tracker.csv")

# Columns
df = df[["age", "gender", "heart_rate_avg", "workout_type", "mood", "calories_burned"]]

# Encoding
df["gender"] = df["gender"].map({"Male": 0, "Female": 1})
df["mood"] = df["mood"].map({"Happy": 2, "Neutral": 1, "Sad": 0})
df["workout_type"] = df["workout_type"].map({
    "Gym": 0, "Yoga": 1, "Cycling": 2, "Swimming": 3
})

df = df.dropna()

# Features
X = df[["age", "gender", "heart_rate_avg", "workout_type", "mood"]]
y = df["calories_burned"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
score = r2_score(y_test, y_pred)

print("Model Accuracy:", score)

# Save
joblib.dump(model, "model.pkl")
print("✅ Model saved")