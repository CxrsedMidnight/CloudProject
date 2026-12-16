import argparse
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--images-dir", default="raw_images")
    parser.add_argument("--labels-dir", default="raw_labels")
    parser.add_argument("--model", default="yolov8n-seg.pt")
    parser.add_argument("--conf", type=float, default=0.5)
    args = parser.parse_args()

    images_dir = Path(args.images_dir)
    labels_dir = Path(args.labels_dir)
    labels_dir.mkdir(parents=True, exist_ok=True)

    model = YOLO(args.model)
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    image_files = sorted(
        [p for p in images_dir.iterdir() if p.is_file() and p.suffix.lower() in exts]
    )

    saved_count = 0
    for img_path in image_files:
        result = model.predict(str(img_path), conf=args.conf, verbose=False)[0]
        if result.masks is None or len(result.masks.xyn) == 0:
            print(f"Geen maskers gevonden voor {img_path.name}, overgeslagen.")
            continue

        lines = []
        classes = result.boxes.cls.tolist() if result.boxes is not None else [0] * len(result.masks.xyn)
        for cls_id, poly in zip(classes, result.masks.xyn):
            if len(poly) < 3:
                continue
            coords = " ".join(f"{x:.6f} {y:.6f}" for x, y in poly)
            lines.append(f"{int(cls_id)} {coords}")

        if lines:
            out_txt = labels_dir / f"{img_path.stem}.txt"
            out_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
            saved_count += 1

    print(f"Klaar: {saved_count} labelbestanden weggeschreven naar {labels_dir}")


if __name__ == "__main__":
    main()