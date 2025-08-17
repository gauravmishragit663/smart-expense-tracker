import boto3
import csv
import os
import json
from io import StringIO

dynamodb = boto3.resource("dynamodb")
s3 = boto3.client("s3")

TABLE_NAME = os.environ.get("DDB_TABLE", "Transactions")
PROCESSED_PREFIX = os.environ.get("PROCESSED_PREFIX", "processed/")

def lambda_handler(event, context):
    table = dynamodb.Table(TABLE_NAME)

    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        # Read CSV from S3
        response = s3.get_object(Bucket=bucket, Key=key)
        csv_content = response['Body'].read().decode('utf-8')

        reader = csv.DictReader(StringIO(csv_content))
        processed_data = []

        for row in reader:
            # Assign a category (dummy logic)
            amount = float(row.get('Amount', 0))
            category = "Other"
            if "grocery" in row.get('Description', '').lower():
                category = "Groceries"
            elif amount > 1000:
                category = "High Value"

            item = {
                "transactionId": row["TransactionID"],
                "date": row["Date"],
                "description": row["Description"],
                "amount": str(amount),
                "category": category
            }

            # Save into DynamoDB
            table.put_item(Item=item)
            processed_data.append(item)

        # Save JSONL back to S3
        processed_key = PROCESSED_PREFIX + key.split("/")[-1].replace(".csv", ".jsonl")
        jsonl_content = "\n".join([json.dumps(d) for d in processed_data])
        s3.put_object(Bucket=bucket, Key=processed_key, Body=jsonl_content)

    return {"status": "success", "records": len(processed_data)}
