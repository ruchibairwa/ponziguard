import sys
import joblib
import numpy as np
from bytecode_features import extract_features

if len(sys.argv) != 2:
    print("Usage: python3 detection/predict_contract.py <contract.bin>")
    sys.exit(1)

path = sys.argv[1]

try:
    model = joblib.load("results/ponziguard_model.joblib")
    features = np.array([extract_features(path)], dtype=float)

    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    classes = list(model.classes_)
    ponzi_probability = probabilities[classes.index(1)]

    print("\n===== PONZIGUARD CONTRACT ANALYSIS =====")
    print("Contract bytecode:", path)
    print("Prediction:", "PONZI" if prediction == 1 else "NON-PONZI")
    print(f"Ponzi probability: {ponzi_probability * 100:.2f}%")
    print("Risk status:", "HIGH" if prediction == 1 else "LOW")
    print("\nNote: ML screening only; this is not proof of fraud.")

except Exception as e:
    print("Error:", e)
    sys.exit(1)
