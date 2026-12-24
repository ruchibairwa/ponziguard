import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report, confusion_matrix, accuracy_score
)
import joblib
from dataset import load_dataset

X, y = load_dataset()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=300,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)
pred = model.predict(X_test)

os.makedirs("results", exist_ok=True)
joblib.dump(model, "results/ponziguard_model.joblib")

print("\n===== MODEL EVALUATION =====")
print("Training samples:", len(y_train))
print("Testing samples:", len(y_test))
print("Accuracy:", round(accuracy_score(y_test, pred), 4))
print("\nClassification Report:")
print(classification_report(
    y_test, pred,
    target_names=["Non-Ponzi", "Ponzi"],
    zero_division=0
))
print("Confusion Matrix:")
print(confusion_matrix(y_test, pred))
print("\nModel saved: results/ponziguard_model.joblib")
