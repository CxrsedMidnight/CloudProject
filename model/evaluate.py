import argparse
import sys
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="model/artifacts/best.pt")
    parser.add_argument("--data", default="data/dataset.yaml")
    parser.add_argument("--min-map50", type=float, default=0.1)
    parser.add_argument("--imgsz", type=int, default=640)
    args = parser.parse_args()

    model_path = Path(args.model)
    if not model_path.exists():
        print(f"Modelbestand niet gevonden: {model_path}", file=sys.stderr)
        sys.exit(1)

    model = YOLO(str(model_path))
    metrics = model.val(data=args.data, imgsz=args.imgsz, verbose=False)

    # Gebruik segmentatie-mAP50 indien beschikbaar, anders box-mAP50
    seg_metrics = getattr(metrics, "seg", None)
    map50 = float(seg_metrics.map50) if seg_metrics is not None else float(metrics.box.map50)

    print(f"Evaluatie voltooid - mAP50: {map50:.4f} (drempel: {args.min_map50:.4f})")

    if map50 < args.min_map50:
        print("Score ligt onder de drempelwaarde. Model afgekeurd.", file=sys.stderr)
        sys.exit(1)

    print("Model goedgekeurd boven de drempelwaarde.")


if __name__ == "__main__":
    main()