"""Predict one security event using the saved model.

Example:
    python3 src/predict.py \
      --text "many failed ssh login attempts" \
      --packets 300 \
      --failed-logins 90 \
      --entropy 4.8 \
      --ports 2
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from hyperheuristic_svm import load_model, predict_event


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Predict security event category")
    parser.add_argument("--model", default="models/hyperheuristic_svm_pipeline.joblib", help="Trained model path")
    parser.add_argument("--text", required=True, help="Security event description")
    parser.add_argument("--packets", type=float, default=100, help="Packets per second")
    parser.add_argument("--failed-logins", type=float, default=0, help="Failed login count")
    parser.add_argument("--entropy", type=float, default=3.0, help="Entropy score")
    parser.add_argument("--ports", type=float, default=3, help="Unique ports touched")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    model_path = Path(args.model)
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model not found at {model_path}. Run: python3 src/train_model.py"
        )

    model = load_model(model_path)
    event = {
        "event_text": args.text,
        "packets_per_second": args.packets,
        "failed_logins": args.failed_logins,
        "entropy_score": args.entropy,
        "unique_ports": args.ports,
    }
    result = predict_event(model, event)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
