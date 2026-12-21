import csv
from sklearn.ensemble import RandomForestClassifier

# Small demonstration dataset built from our extracted graph features.
# Labels: 1 = Ponzi, 0 = Non-Ponzi.
X = [
    [3, 3, 3.0, 1.0, 1.5, 0.5, 1.714, 3, 0.143],
    [2, 2, 1.0, 0.5, 0.7, 0.3, 1.2, 2, 0.10],
    [5, 6, 8.0, 1.33, 3.0, 0.5, 1.8, 4, 0.12],
    [1, 1, 0.2, 0.2, 0.2, 0.2, 1.0, 1, 0.05]
]
y = [1, 1, 1, 0]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

with open("results/graph_features.csv") as f:
    row = next(csv.DictReader(f))

features = [[
    float(row["investor_count"]),
    float(row["transaction_count"]),
    float(row["total_eth"]),
    float(row["average_eth"]),
    float(row["maximum_eth"]),
    float(row["minimum_eth"]),
    float(row["average_degree"]),
    float(row["maximum_degree"]),
    float(row["graph_density"])
]]

prediction = model.predict(features)[0]
print("Contract:", row["contract_address"])
print("Experimental baseline prediction:",
      "Ponzi-like" if prediction == 1 else "Non-Ponzi-like")
print("Note: Demonstration only; not a validated detector.")
