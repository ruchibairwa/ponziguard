import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_validate, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from dataset import load_dataset

X, y = load_dataset()

models = {
    "Always Non-Ponzi": DummyClassifier(strategy="most_frequent"),
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(class_weight="balanced", max_iter=5000),
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=300, class_weight="balanced", random_state=42, n_jobs=-1
    ),
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
metrics = ["accuracy", "precision", "recall", "f1"]

for name, model in models.items():
    scores = cross_validate(model, X, y, cv=cv, scoring=metrics)
    print(f"\n===== {name}: 5-fold cross-validation =====")
    for metric in metrics:
        values = scores["test_" + metric]
        print(f"{metric}: {values.mean():.4f} (+/- {values.std():.4f})")
    print("Confusion matrix [[TN, FP], [FN, TP]]:")
    print(confusion_matrix(y, cross_val_predict(model, X, y, cv=cv)))
