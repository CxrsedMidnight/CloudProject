import argparse
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/dataset.yaml")
    parser.add_argument("--base-model", default="yolov8n-seg.pt")
    parser.add_argument("--current-model", default="model/artifacts/best.pt")
    parser.add_argument("--output", default="model/artifacts/best.pt")
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=8)
    args = parser.parse_args()

    current_path = Path(args.current_model)
    start_weights = str(current_path) if current_path.exists() else args.base_model
    print(f"Starten met gewichten uit: {start_weights}")

    model = YOLO(start_weights)
    results = model.train(
        data=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        project="runs/segment",
        name="retrain_run",
        exist_ok=True,
    )

    trained_best = Path(results.save_dir) / "weights" / "best.pt"
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(trained_best.read_bytes())
    print(f"Nieuw model opgeslagen in: {out_path}")


if __name__ == "__main__":
    main()