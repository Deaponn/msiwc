import time
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "ready.csv"
RESULTS_PATH = ROOT / "results" / "experiment.csv"

# Eksperyment (materiał na zajęcia 4): jak głębokość drzewa wpływa na wyniki.
# Główny wynik projektu nadal pochodzi z train.py (max_depth=5).
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Brak {DATA_PATH.relative_to(ROOT)}. Uruchom najpierw prepare_data.py."
    )
df = pd.read_csv(DATA_PATH)
X = df.drop(columns="label")
y = df["label"]

# Ten sam podział co w train.py, żeby wyniki były porównywalne.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

rows = []
for depth in [3, 5, 10, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)

    start = time.perf_counter()
    model.fit(X_train, y_train)
    train_time = time.perf_counter() - start

    y_pred = model.predict(X_test)
    rows.append({
        "max_depth": "brak limitu" if depth is None else depth,
        "accuracy": accuracy_score(y_test, y_pred),
        "f1_dos_hulk": f1_score(y_test, y_pred, pos_label=1, zero_division=0),
        "czas_trenowania_s": train_time,
    })

results = pd.DataFrame(rows).round(4)
print(results.to_string(index=False))

RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
results.to_csv(RESULTS_PATH, index=False)
print(f"\nZapisano {RESULTS_PATH.relative_to(ROOT)}")
