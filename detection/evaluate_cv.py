import os
import hashlib
import numpy as np

from bytecode_features import extract_features
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate

BASE = "dataset/original"

X, y, hashes = [], [], set()
skipped = 0
duplicates = 0

for folder, label in [("ponzi", 1), ("non_ponzi", 0)]:
    root = os.path.join(BASE, folder)

    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != "__MACOSX"]

        for name in files:
            if not name.endswith(".bin"):
                continue

            path = os.path.join(current, name)

            try:
                with open(path, "r") as f:
                    code = "".join(f.read().strip().removeprefix("0x").split())

                digest = hashlib.sha256(bytes.fromhex(code)).hexdigest()

                if digest in hashes:
                    duplicates += 1
                    continue

                features = extract_features(path)
                hashes.add(digest)
                X.append(features)
                y.append(label)

            except Exception:
                skipped += 1

X = np.array(X, dtype=float)
y = np.array(y)

print("Unique contracts:", len(y))
print("Ponzi:", sum(y == 1))
print("Non-Ponzi:", sum(y == 0))
print("Duplicates removed:", duplicates)
print("Skipped:", skipped)

model = RandomForestClassifier(
    n_estimators=300,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores = cross_validate(
    model, X, y,
    cv=cv,
    scoring=["accuracy", "precision", "recall", "f1"],
    n_jobs=1
)

print("\n===== 5-FOLD CROSS VALIDATION =====")

for metric in ["accuracy", "precision", "recall", "f1"]:
    values = scores["test_" + metric]
    print(f"{metric}: {values.mean():.4f} (+/- {values.std():.4f})")
    print(" Fold scores:", np.round(values, 4))
