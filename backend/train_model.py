
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load industrial dataset
data = pd.read_csv("backend/Steel_industry_data.csv")

# 2. Select input features
features = [
    "Usage_kWh",
    "Lagging_Current_Reactive.Power_kVarh",
    "Leading_Current_Reactive_Power_kVarh",
    "CO2(tCO2)",
    "Lagging_Current_Power_Factor",
    "Leading_Current_Power_Factor",
    "NSM",
    "WeekStatus",
    "Day_of_week"
]

X = data[features]
y = data["Load_Type"]

# 3. Convert text columns into numerical values
X = pd.get_dummies(X, columns=["WeekStatus", "Day_of_week"])

# 4. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. Train Random Forest
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# 6. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("CarbonIQ Random Forest Model")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# 7. Save trained model and feature information
joblib.dump(
    {
        "model": model,
        "features": list(X.columns)
    },
    "backend/carboniq_model.joblib"
)

print("\nModel saved successfully!")
