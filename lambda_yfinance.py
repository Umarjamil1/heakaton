import yfinance as yf
import pandas as pd
import json
import boto3
from datetime import datetime

s3 = boto3.client("s3")

def lambda_handler(event, context):

    # get list of S&P 500 symbols
    df = pd.read_html("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies")[0]
    symbols = df["Symbol"].tolist()

    all_data = {}

    for sym in symbols:
        data = yf.download(sym, interval="1m", period="1d")
        all_data[sym] = data.tail(1).to_dict()  # last 1 minute

    now = datetime.utcnow()
    key = f"raw/yahoofinance/{now:%Y/%m/%d/%H%M}.json"

    s3.put_object(
        Bucket="data-hackathon-smit-yourname",
        Key=key,
        Body=json.dumps(all_data)
    )

    return {"status": "success"}
