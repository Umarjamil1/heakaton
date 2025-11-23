import requests
import json
import boto3
from datetime import datetime

s3 = boto3.client("s3")

def lambda_handler(event, context):

    url = "https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing?start=1&limit=10"
    data = requests.get(url).json()

    now = datetime.utcnow()
    key = f"raw/coinmarketcap/{now:%Y/%m/%d/%H%M}.json"

    s3.put_object(
        Bucket="data-hackathon-smit-yourname",
        Key=key,
        Body=json.dumps(data)
    )

    return {"status": "success"}
