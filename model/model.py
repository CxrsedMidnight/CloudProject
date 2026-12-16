from ultralytics import YOLO
import numpy as np
import cv2
import os


MODEL_PATH = os.getenv("MODEL_PATH", "yolov8n-seg.pt")
model = YOLO(MODEL_PATH)

def verwijder_achtergrond(afbeelding_bytes):
    afbeelding = cv2.imdecode(np.frombuffer(afbeelding_bytes, np.uint8), cv2.IMREAD_COLOR)
    resultaat = model.predict(afbeelding, verbose=False, conf=0.1)[0]

    if resultaat.masks is None:
        return None

    mask = np.zeros(afbeelding.shape[:2], dtype=np.uint8)
    polygonen = [p.astype(np.int32) for p in resultaat.masks.xy]
    cv2.fillPoly(mask, polygonen, 255)

    afbeelding = cv2.cvtColor(afbeelding, cv2.COLOR_BGR2BGRA)
    afbeelding[:, :, 3] = mask

    return cv2.imencode(".png", afbeelding)[1].tobytes()