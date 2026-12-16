import base64
import json
from pathlib import Path
import boto3
from botocore.config import Config

runtime = boto3.client(
    "sagemaker-runtime",
    region_name="eu-central-1",
    config=Config(read_timeout=240, retries={"max_attempts": 1}),
)

image_path = Path(r"data/images/train/PandaImage.jpg")
image_b64 = base64.b64encode(image_path.read_bytes()).decode("utf-8")
payload = {"image": image_b64}

response = runtime.invoke_endpoint(
    EndpointName="MyFirstEndpoint",
    ContentType="application/json",
    Accept="application/json",
    Body=json.dumps(payload).encode("utf-8"),
)

body_text = response["Body"].read().decode("utf-8")
print("Statuscode:", response["ResponseMetadata"]["HTTPStatusCode"])
print("Antwoord:", body_text)

#test
