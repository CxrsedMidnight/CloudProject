import base64
import io
import json
import boto3
from botocore.config import Config
from flask import Flask, request
from PIL import Image, ImageDraw

try:
    print(boto3.client("sts", region_name="eu-central-1").get_caller_identity())  # Debug
except Exception as e:
    print(f"STS check mislukt: {e}")

app = Flask(__name__)

sagemaker_runtime = boto3.client(
    "sagemaker-runtime",
    region_name="eu-central-1",
    config=Config(read_timeout=120, connect_timeout=15),
)

PAGINA = """
<!doctype html>
<h2>Achtergrond verwijderen</h2>
<form action="/upload" method="post" enctype="multipart/form-data">
  <input type="file" name="file" accept="image/*" required>
  <button type="submit">Verwerk</button>
</form>
"""


def verwijder_achtergrond_met_polygon(img: Image.Image, polygon: list) -> Image.Image:
    rgba = img.convert("RGBA")
    breedte, hoogte = rgba.size
    masker = Image.new("L", (breedte, hoogte), 0)

    punten = [
        (float(punt[0]) * breedte, float(punt[1]) * hoogte)
        for punt in polygon
        if len(punt) >= 2
    ]
    if len(punten) >= 3:
        ImageDraw.Draw(masker).polygon(punten, fill=255)

    rgba.putalpha(masker)
    return rgba


@app.get("/")
def home():
    return PAGINA


@app.post("/upload")
def upload():
    bestand = request.files["file"]
    image_bytes = bestand.read()

    payload = {"image": base64.b64encode(image_bytes).decode("utf-8")}
    response = sagemaker_runtime.invoke_endpoint(
        EndpointName="MyFirstEndpoint",
        ContentType="application/json",
        Accept="application/json",
        Body=json.dumps(payload).encode("utf-8"),
    )

    resultaat = json.loads(response["Body"].read().decode("utf-8"))
    detecties = resultaat.get("detections", [])

    origineel = Image.open(io.BytesIO(image_bytes))
    if detecties and detecties[0].get("mask_polygon"):
        uitvoer_img = verwijder_achtergrond_met_polygon(
            origineel, detecties[0]["mask_polygon"]
        )
    else:
        uitvoer_img = origineel.convert("RGBA")

    buffer = io.BytesIO()
    uitvoer_img.save(buffer, format="PNG")
    b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return PAGINA + f"""
    <div style="background: #ccc; display: inline-block;">
    <img src="data:image/png;base64,{b64}" style="max-width: 600px;">
    </div>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)