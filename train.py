import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "ready.csv"
PREDICTIONS_PATH = ROOT / "results" / "predictions.csv"
FEATURE_IMPORTANCE_PATH = ROOT / "results" / "feature_importance.png"

# Wczytanie danych: label = odpowiedź (0 = ruch normalny, 1 = DoS Hulk),
# wszystkie pozostałe kolumny to cechy (bez nazw wpisanych na sztywno).
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Brak {DATA_PATH.relative_to(ROOT)}. Uruchom najpierw prepare_data.py."
    )
df = pd.read_csv(DATA_PATH)
X = df.drop(columns="label")
y = df["label"]

# Podział 80/20 z zachowaniem proporcji klas w obu częściach.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# Jedno drzewo decyzyjne, trenowane tylko na części treningowej.
model = DecisionTreeClassifier(max_depth=5, random_state=42)

start = time.perf_counter()
model.fit(X_train, y_train)
train_time = time.perf_counter() - start

start = time.perf_counter()
y_pred = model.predict(X_test)
predict_time = time.perf_counter() - start

# Wynik dla osoby 3: jeden wiersz na każdy przykład testowy.
PREDICTIONS_PATH.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame({"y_true": y_test.values, "y_pred": y_pred}).to_csv(
    PREDICTIONS_PATH, index=False
)

print("Zbiór treningowy:", len(X_train), "przykładów")
print("Zbiór testowy:", len(X_test), "przykładów")
print("Liczba cech:", X.shape[1])
print(f"Czas trenowania: {train_time:.3f} s")
print(f"Czas predykcji: {predict_time:.3f} s")
print("Parametry drzewa:", model.get_params())

# Dodatek: które cechy najbardziej decydują o wykryciu ataku (na slajd / do raportu).
importances = pd.Series(model.feature_importances_, index=X.columns)
top_importances = importances.sort_values(ascending=False).head(10)
print("\nNajważniejsze cechy:")
print(top_importances.head(5).round(4).to_string())

fig, ax = plt.subplots(figsize=(7.2, 4.8))
top_importances.sort_values().plot.barh(ax=ax, color="#4472c4")
ax.set_xlabel("Ważność cechy (feature importance)")
ax.set_ylabel("Cecha")
ax.set_title("10 najważniejszych cech drzewa decyzyjnego")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
FEATURE_IMPORTANCE_PATH.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(FEATURE_IMPORTANCE_PATH, dpi=180, bbox_inches="tight")
plt.close(fig)
