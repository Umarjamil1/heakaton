import requests
import json
import boto3
from datetime import datetime

APP_ID = "YOUR_APP_ID"
s3 = boto3.client("s3")

def lambda_handler(event, context):

    url = f"https://openexchangerates.org/api/latest.json?app_id={APP_ID}"
    data = requests.get(url).json()

    now = datetime.utcnow()
    key = f"raw/openexchangerates/{now:%Y/%m/%d/%H%M}.json"

    s3.put_object(
        Bucket="data-hackathon-smit-yourname",
        Key=key,
        Body=json.dumps(data)
    )

    return {"status": "success"}
