"""
W9D1: MLflow Tracking — Log DA Experiments
Run two classifiers on the sklearn Breast Cancer dataset and log each run.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS_DIR = ROOT / "artifacts"
ARTIFACTS_DIR.mkdir(exist_ok=True)

# Load a built-in, reproducible dataset (no separate download required).
dataset = load_breast_cancer(as_frame=True)
X = dataset.data
y = dataset.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

mlflow.set_tracking_uri(f"sqlite:///{(ROOT / 'mlflow.db').as_posix()}")
mlflow.set_experiment("W9D1_Breast_Cancer_Classification")

models = [
    (
        "LogisticRegression",
        Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=2000, C=1.0, random_state=42)),
        ]),
        {"model_type": "LogisticRegression", "C": 1.0, "max_iter": 2000},
    ),
    (
        "RandomForest",
        RandomForestClassifier(
            n_estimators=150, max_depth=8, random_state=42, class_weight="balanced"
        ),
        {
            "model_type": "RandomForest",
            "n_estimators": 150,
            "max_depth": 8,
            "class_weight": "balanced",
        },
    ),
]

for run_name, model, params in models:
    with mlflow.start_run(run_name=run_name):
        mlflow.log_params(params)
        mlflow.log_param("dataset", "sklearn_breast_cancer")
        mlflow.log_param("test_size", 0.20)
        mlflow.log_param("random_state", 42)

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        metrics = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1_score": f1_score(y_test, predictions, zero_division=0),
        }
        mlflow.log_metrics(metrics)

        # Save and log confusion matrix as a PNG artifact.
        cm = confusion_matrix(y_test, predictions)
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.imshow(cm, interpolation="nearest")
        ax.set_title(f"Confusion Matrix — {run_name}")
        ax.set_xlabel("Predicted label")
        ax.set_ylabel("True label")
        ax.set_xticks([0, 1], labels=dataset.target_names)
        ax.set_yticks([0, 1], labels=dataset.target_names)
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                ax.text(j, i, str(cm[i, j]), ha="center", va="center")
        fig.tight_layout()

        image_path = ARTIFACTS_DIR / f"{run_name.lower()}_confusion_matrix.png"
        fig.savefig(image_path, dpi=150)
        plt.close(fig)
        mlflow.log_artifact(str(image_path), artifact_path="evaluation")

        # Log the trained estimator as an MLflow model artifact.
        mlflow.sklearn.log_model(
    model,
    name="model",
    skops_trusted_types=["sklearn.tree._tree.Tree"]
)

        report_path = ARTIFACTS_DIR / f"{run_name.lower()}_classification_report.txt"
        report_path.write_text(
            classification_report(y_test, predictions, target_names=dataset.target_names),
            encoding="utf-8",
        )
        mlflow.log_artifact(str(report_path), artifact_path="evaluation")

        print(f"\n{run_name}")
        for metric, value in metrics.items():
            print(f"  {metric}: {value:.4f}")

print("\nFinished. Open the MLflow UI to compare the two runs.")
print("Tracking data is saved in the local ./mlruns directory.")
