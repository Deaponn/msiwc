from pathlib import Path
import numpy as np
import pandas as pd

SRC = Path(__file__).parent / "data.csv"
OUT = Path(__file__).parent / "data" / "ready.csv"

# Kolumny do usunięcia (identyfikatory, czas i porty - żeby model nie uczył się np. portu 80)
DROP = [
    "Label", "Flow ID", "Source IP", "Source Port",
    "Destination IP", "Destination Port", "Protocol", "Timestamp",
]


def main():
    # Wczytanie danych i usunięcie zbędnych spacji z nazw kolumn
    df = pd.read_csv(SRC, encoding="latin1", low_memory=False)
    df.columns = df.columns.str.strip()
    df["Label"] = df["Label"].str.strip()

    print(f"Wczytano {SRC.name}: {len(df)} wierszy, {df.shape[1]} kolumn")
    print(df["Label"].value_counts(), "\n")

    # Wybór tylko dwóch klas i zamiana na 0 (BENIGN) oraz 1 (DoS Hulk)
    df = df[df["Label"].isin(["BENIGN", "DoS Hulk"])].copy()
    y = (df["Label"] == "DoS Hulk").astype(int)

    # Usunięcie niepotrzebnych kolumn oraz duplikatów (np. "Fwd Header Length.1")
    X = df.drop(columns=DROP, errors="ignore")
    X = X.loc[:, ~X.columns.str.endswith(".1")]

    # Konwersja cech na liczby i dodanie kolumny z etykietą
    X = X.apply(pd.to_numeric, errors="coerce")
    X["label"] = y.values

    before = X["label"].value_counts().sort_index()

    # Usunięcie wartości nieskończonych (Inf) i braków (NaN)
    X = X.replace([np.inf, -np.inf], np.nan).dropna()
    after = X["label"].value_counts().sort_index()

    # Zapis gotowego zbioru
    OUT.parent.mkdir(parents=True, exist_ok=True)
    X.to_csv(OUT, index=False)

    print(f"Zapisano: {OUT} ({len(X)} wierszy, {X.shape[1] - 1} cech + label)")
    print(f"0 (BENIGN):   {before[0]} -> {after[0]}")
    print(f"1 (DoS Hulk): {before[1]} -> {after[1]}")


if __name__ == "__main__":
    main()