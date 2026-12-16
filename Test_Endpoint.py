import json
import boto3

runtime = boto3.client("sagemaker-runtime", region_name="eu-central-1")

payload = {"inputs": "test"}

response = runtime.invoke_endpoint(
    EndpointName="MyFirstEndpoint",
    ContentType="application/json",
    Accept="application/json",
    Body=json.dumps(payload).encode("utf-8"),
)

body_text = response["Body"].read().decode("utf-8")
print("Statuscode:", response["ResponseMetadata"]["HTTPStatusCode"])
print("Antwoord:", body_text)