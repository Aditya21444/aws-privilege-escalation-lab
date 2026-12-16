import boto3
import json

def handler(event, context):
    iam = boto3.client("iam")
    users = iam.list_users()
    return {
        "statusCode": 200,
        "body": json.dumps([u["UserName"] for u in users["Users"]])
    }