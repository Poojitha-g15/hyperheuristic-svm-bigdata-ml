"""Train the hyper-heuristic SVM classifier.

Usage:
    python3 src/train_model.py
    python3 src/train_model.py --data data/sample_network_events.csv --model models/security_svm.joblib
"""

from __future__ import annotations

import argparse
from pathlib import Path

from hyperheuristic_svm import train_best_model, load_dataset, select_best_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train Hyper-Heuristic SVM classifier")
    parser.add_argument("--data", default="data/sample_network_events.csv", help="CSV dataset path")
    parser.add_argument("--model", default="models/hyperheuristic_svm_pipeline.joblib", help="Output model path")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data_path = Path(args.data)
    model_path = Path(args.model)

    df = load_dataset(data_path)
    _, results = select_best_config(df)

    print("Candidate model comparison")
    print("-" * 78)
    for result in results:
        print(
            f"{result.config.name:14} | "
            f"accuracy={result.accuracy:.3f} | "
            f"macro_f1={result.macro_f1:.3f} | "
            f"benign_fpr={result.benign_false_positive_rate:.3f} | "
            f"objective={result.objective_score:.3f}"
        )

    best_result = train_best_model(data_path, model_path)
    print("\nBest model saved")
    print("-" * 78)
    print(f"Model path: {model_path}")
    print(f"Best config: {best_result.config.name}")
    print(f"Kernel: {best_result.config.kernel}")
    print(f"C value: {best_result.config.c_value}")
    print(f"Objective score: {best_result.objective_score:.3f}")


if __name__ == "__main__":
    main()
