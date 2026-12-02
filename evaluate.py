"""Evaluate predictions produced by train.py.

Expected input: results/predictions.csv with columns y_true,y_pred.
The script writes machine-readable metrics and a confusion matrix to results/.
"""

from pathlib import Path
import json

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)


ROOT = Path(__file__).resolve().parent
PREDICTIONS_PATH = ROOT / "results" / "predictions.csv"
EVALUATION_PATH = ROOT / "results" / "evaluation.json"
MATRIX_PATH = ROOT / "results" / "confusion_matrix.csv"


def evaluate(predictions: pd.DataFrame) -> dict:
    """Return metrics and a [[TN, FP], [FN, TP]] confusion matrix."""
    required = {"y_true", "y_pred"}
    missing = required - set(predictions.columns)
    if missing:
        raise ValueError(
            f"Brak wymaganych kolumn: {', '.join(sorted(missing))}. "
            "Oczekiwano: y_true,y_pred."
        )
    if predictions.empty:
        raise ValueError("Plik predykcji nie zawiera żadnych wierszy.")

    y_true = predictions["y_true"]
    y_pred = predictions["y_pred"]
    allowed = {0, 1}
    observed = set(y_true.dropna().unique()) | set(y_pred.dropna().unique())
    if not observed <= allowed:
        raise ValueError("Etykiety y_true i y_pred muszą należeć do zbioru {0, 1}.")
    if y_true.isna().any() or y_pred.isna().any():
        raise ValueError("Kolumny y_true i y_pred nie mogą zawierać braków.")

    matrix = confusion_matrix(y_true, y_pred, labels=[0, 1])
    tn, fp, fn, tp = matrix.ravel()
    return {
        "n_test": int(len(predictions)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_class_1": float(
            precision_score(y_true, y_pred, pos_label=1, zero_division=0)
        ),
        "recall_class_1": float(
            recall_score(y_true, y_pred, pos_label=1, zero_division=0)
        ),
        "f1_class_1": float(f1_score(y_true, y_pred, pos_label=1, zero_division=0)),
        "confusion_matrix": {
            "labels": ["normalny (0)", "DoS Hulk (1)"],
            "rows": ["rzeczywista: normalny (0)", "rzeczywista: DoS Hulk (1)"],
            "columns": ["predykcja: normalny (0)", "predykcja: DoS Hulk (1)"],
            "values": [[int(tn), int(fp)], [int(fn), int(tp)]],
        },
        "missed_attacks_fn": int(fn),
        "false_alarms_fp": int(fp),
    }


def main() -> None:
    if not PREDICTIONS_PATH.exists():
        raise FileNotFoundError(
            f"Nie znaleziono {PREDICTIONS_PATH.relative_to(ROOT)}. "
            "Najpierw uruchom train.py albo dodaj plik z kolumnami y_true,y_pred."
        )

    predictions = pd.read_csv(PREDICTIONS_PATH)
    result = evaluate(predictions)
    EVALUATION_PATH.parent.mkdir(parents=True, exist_ok=True)
    EVALUATION_PATH.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    pd.DataFrame(
        result["confusion_matrix"]["values"],
        index=["actual_0_normal", "actual_1_DoS_Hulk"],
        columns=["predicted_0_normal", "predicted_1_DoS_Hulk"],
    ).to_csv(MATRIX_PATH, index=True)

    print(f"Test examples: {result['n_test']}")
    print(f"Accuracy: {result['accuracy']:.4f}")
    print(f"Precision (class 1): {result['precision_class_1']:.4f}")
    print(f"Recall (class 1): {result['recall_class_1']:.4f}")
    print(f"F1 (class 1): {result['f1_class_1']:.4f}")
    print("Confusion matrix [[TN, FP], [FN, TP]]:")
    print(result["confusion_matrix"]["values"])
    print(
        f"Model przeoczył {result['missed_attacks_fn']} ataków i zgłosił "
        f"{result['false_alarms_fp']} fałszywych alarmów."
    )


if __name__ == "__main__":
    main()
