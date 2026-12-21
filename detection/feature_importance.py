import csv
import joblib

model = joblib.load("results/ponziguard_model.joblib")

names = [f"opcode_{i:02x}" for i in range(256)] + [
    "bytecode_length", "opcode_count", "push_count",
    "CALLER", "CALLVALUE", "SSTORE", "CALL",
    "DELEGATECALL", "STATICCALL", "SELFDESTRUCT",
    "JUMP", "JUMPI"
]

importance = sorted(
    zip(names, model.feature_importances_),
    key=lambda x: x[1],
    reverse=True
)

with open("results/feature_importance.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Feature", "Importance"])
    writer.writerows(importance)

print("Top 15 important features:")
for name, score in importance[:15]:
    print(f"{name}: {score:.4f}")

print("\nSaved: results/feature_importance.csv")
