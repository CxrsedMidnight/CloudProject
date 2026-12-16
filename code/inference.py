import io
import json
import os
import numpy as np
from PIL import Image
from ultralytics import YOLO


def model_fn(model_dir):
    """Laadt het getrainde YOLO-model vanuit model_dir."""
    model_path = os.path.join(model_dir, "best.pt")
    return YOLO(model_path)


def input_fn(request_body, content_type="application/x-image"):
    """Zet binnenkomende ruwe bytes of JSON-base64 om naar een PIL Image."""
    if content_type == "application/json":
        payload = json.loads(request_body)
        import base64

        image_bytes = base64.b64decode(payload["image"])
        return Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Standaard voor directe binaire afbeeldingen (JPEG/PNG)
    return Image.open(io.BytesIO(request_body)).convert("RGB")


def predict_fn(input_data, model):
    """Voert segmentatie uit op de afbeelding."""
    results = model.predict(source=input_data, verbose=False)
    return results[0]


def output_fn(prediction, accept="application/json"):
    """Zet het segmentatieresultaat om naar JSON."""
    output = {"detections": []}

    boxes = prediction.boxes
    masks = prediction.masks

    if boxes is not None and len(boxes) > 0:
        cls_list = boxes.cls.cpu().numpy().tolist()
        conf_list = boxes.conf.cpu().numpy().tolist()
        xyxy_list = boxes.xyxy.cpu().numpy().tolist()
        poly_list = masks.xyn if masks is not None else [None] * len(cls_list)

        for cls_id, conf, box, poly in zip(cls_id_list := cls_list, conf_list, xyxy_list, poly_list):
            item = {
                "class_id": int(cls_id),
                "class_name": prediction.names[int(cls_id)],
                "confidence": round(float(conf), 4),
                "box_xyxy": [round(float(x), 2) for x in box],
                "mask_polygon": poly.tolist() if poly is not None else None,
            }
            output["detections"].append(item)

    return json.dumps(output), "application/json"