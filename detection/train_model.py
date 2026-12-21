import os
import csv
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report, confusion_matrix, accuracy_score
)
import joblib
from bytecode_features import extract_features

BASE = "dataset/original"

X, y, paths = [], [], []
errors = 0

for folder, label in [("ponzi", 1), ("non_ponzi", 0)]:
    root = os.path.join(BASE, folder)

    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != "__MACOSX"]

        for name in files:
            if not name.endswith(".bin"):
                continue

            path = os.path.join(current, name)

            try:
                X.append(extract_features(path))
                y.append(label)
                paths.append(path)
            except Exception:
                errors += 1

X = np.array(X, dtype=float)
y = np.array(y)

print("Dataset loaded")
print("Total contracts:", len(y))
print("Ponzi:", int(sum(y == 1)))
print("Non-Ponzi:", int(sum(y == 0)))
print("Skipped files:", errors)

if len(set(y)) != 2 or min(np.bincount(y)) < 2:
    raise ValueError("Not enough samples from both classes")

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
