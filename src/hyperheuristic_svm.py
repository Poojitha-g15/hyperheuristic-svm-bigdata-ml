"""Hyper-heuristic SVM utilities for big-data security event classification.

This module keeps the ML logic separate from CLI scripts so the project is easy
for recruiters and reviewers to inspect.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.feature_extraction.text import TfidfVectorizer

TEXT_COLUMN = "event_text"
NUMERIC_COLUMNS = ["packets_per_second", "failed_logins", "entropy_score", "unique_ports"]
LABEL_COLUMN = "label"


@dataclass(frozen=True)
class SVMConfig:
    """Candidate SVM configuration evaluated by the hyper-heuristic layer."""

    name: str
    kernel: str
    c_value: float
    gamma: str | float = "scale"


@dataclass(frozen=True)
class EvaluationResult:
    """Cross-validation result for a candidate model."""

    config: SVMConfig
    accuracy: float
    macro_f1: float
    benign_false_positive_rate: float
    objective_score: float


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load and validate the CSV dataset."""
    dataset_path = Path(path)
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    df = pd.read_csv(dataset_path)
    required = {TEXT_COLUMN, *NUMERIC_COLUMNS, LABEL_COLUMN}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    return df.dropna(subset=[TEXT_COLUMN, LABEL_COLUMN]).reset_index(drop=True)


def candidate_configs() -> List[SVMConfig]:
    """Return candidate models for the hyper-heuristic search."""
    return [
        SVMConfig("linear_c_0_5", kernel="linear", c_value=0.5),
        SVMConfig("linear_c_1", kernel="linear", c_value=1.0),
        SVMConfig("linear_c_2", kernel="linear", c_value=2.0),
        SVMConfig("rbf_c_1", kernel="rbf", c_value=1.0, gamma="scale"),
        SVMConfig("rbf_c_2", kernel="rbf", c_value=2.0, gamma="scale"),
        SVMConfig("poly_c_1", kernel="poly", c_value=1.0, gamma="scale"),
    ]


def build_pipeline(config: SVMConfig) -> Pipeline:
    """Build a text + numeric SVM classification pipeline."""
    preprocess = ColumnTransformer(
        transformers=[
            ("text", TfidfVectorizer(ngram_range=(1, 2), min_df=1), TEXT_COLUMN),
            ("numeric", StandardScaler(), NUMERIC_COLUMNS),
        ]
    )

    svm = SVC(
        kernel=config.kernel,
        C=config.c_value,
        gamma=config.gamma,
        class_weight="balanced",
        probability=True,
        random_state=42,
    )

    return Pipeline(steps=[("preprocess", preprocess), ("model", svm)])


def _benign_false_positive_rate(y_true: Iterable[str], y_pred: Iterable[str]) -> float:
    """Measure how often benign events are incorrectly flagged as threats."""
    true_values = list(y_true)
    pred_values = list(y_pred)
    benign_indexes = [i for i, value in enumerate(true_values) if value == "benign"]
    if not benign_indexes:
        return 0.0
    false_positives = sum(1 for i in benign_indexes if pred_values[i] != "benign")
    return false_positives / len(benign_indexes)


def evaluate_config(df: pd.DataFrame, config: SVMConfig, folds: int = 3) -> EvaluationResult:
    """Evaluate one SVM configuration with cross-validation."""
    x = df[[TEXT_COLUMN, *NUMERIC_COLUMNS]]
    y = df[LABEL_COLUMN]

    cv = StratifiedKFold(n_splits=folds, shuffle=True, random_state=42)
    pipeline = build_pipeline(config)
    predictions = cross_val_predict(pipeline, x, y, cv=cv)

    accuracy = accuracy_score(y, predictions)
    macro_f1 = f1_score(y, predictions, average="macro")
    fpr = _benign_false_positive_rate(y, predictions)

    # Bi-objective style scoring:
    # maximize classification quality while reducing benign false positives.
    objective_score = (0.60 * accuracy) + (0.30 * macro_f1) - (0.10 * fpr)

    return EvaluationResult(
        config=config,
        accuracy=accuracy,
        macro_f1=macro_f1,
        benign_false_positive_rate=fpr,
        objective_score=objective_score,
    )


def select_best_config(df: pd.DataFrame) -> Tuple[SVMConfig, List[EvaluationResult]]:
    """Select the best configuration using the hyper-heuristic objective."""
    results = [evaluate_config(df, config) for config in candidate_configs()]
    best = max(results, key=lambda result: result.objective_score)
    return best.config, sorted(results, key=lambda result: result.objective_score, reverse=True)


def train_best_model(dataset_path: str | Path, model_path: str | Path) -> EvaluationResult:
    """Train the best model and save it as a joblib file."""
    df = load_dataset(dataset_path)
    best_config, results = select_best_config(df)
    pipeline = build_pipeline(best_config)
    pipeline.fit(df[[TEXT_COLUMN, *NUMERIC_COLUMNS]], df[LABEL_COLUMN])

    model_output = Path(model_path)
    model_output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"pipeline": pipeline, "best_config": best_config, "results": results}, model_output)

    return next(result for result in results if result.config == best_config)


def load_model(model_path: str | Path) -> Pipeline:
    """Load the saved model pipeline."""
    bundle = joblib.load(model_path)
    return bundle["pipeline"]


def predict_event(model: Pipeline, event: Dict[str, object]) -> Dict[str, object]:
    """Predict the class and confidence for one security event."""
    row = pd.DataFrame([event])
    prediction = model.predict(row)[0]
    probabilities = model.predict_proba(row)[0]
    classes = list(model.classes_)
    confidence = float(max(probabilities))

    return {
        "prediction": prediction,
        "confidence": round(confidence, 4),
        "class_probabilities": {
            label: round(float(prob), 4) for label, prob in zip(classes, probabilities)
        },
    }
