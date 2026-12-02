"""Evaluate predictions produced by train.py.

Expected input: results/predictions.csv with columns y_true,y_pred.
The script writes machine-readable metrics and a confusion matrix to results/.
"""

from pathlib import Path
import json

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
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
CONFUSION_PLOT_PATH = ROOT / "results" / "confusion_matrix.png"
METRICS_PLOT_PATH = ROOT / "results" / "metrics.png"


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


def save_plots(result: dict) -> None:
    """Save publication-ready confusion-matrix and metric plots."""
    values = np.asarray(result["confusion_matrix"]["values"])
    fig, ax = plt.subplots(figsize=(5.4, 4.5))
    image = ax.imshow(values, cmap="Blues")
    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04, label="Liczba przykładów")
    ax.set(
        xticks=[0, 1],
        yticks=[0, 1],
        xticklabels=["normalny (0)", "DoS Hulk (1)"],
        yticklabels=["normalny (0)", "DoS Hulk (1)"],
        xlabel="Klasa przewidziana",
        ylabel="Klasa rzeczywista",
        title="Macierz pomyłek",
    )
    threshold = values.max() / 2 if values.size else 0
    for row in range(2):
        for column in range(2):
            ax.text(
                column,
                row,
                str(values[row, column]),
                ha="center",
                va="center",
                color="white" if values[row, column] > threshold else "black",
                fontsize=13,
            )
    fig.tight_layout()
    fig.savefig(CONFUSION_PLOT_PATH, dpi=180, bbox_inches="tight")
    plt.close(fig)

    metric_names = ["Accuracy", "Precision (1)", "Recall (1)", "F1 (1)"]
    metric_values = [
        result["accuracy"],
        result["precision_class_1"],
        result["recall_class_1"],
        result["f1_class_1"],
    ]
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    bars = ax.bar(metric_names, metric_values, color=["#4472c4", "#70ad47", "#ed7d31", "#a5a5a5"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Wartość")
    ax.set_title("Metryki klasyfikacji")
    ax.grid(axis="y", alpha=0.25)
    for bar, value in zip(bars, metric_values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 0.02, f"{value:.3f}", ha="center")
    fig.tight_layout()
    fig.savefig(METRICS_PLOT_PATH, dpi=180, bbox_inches="tight")
    plt.close(fig)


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
    save_plots(result)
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
