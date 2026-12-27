import json


def lambda_handler(event, context):
    """Return a hello world message in API Gateway proxy format."""
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "hello world"}),
    }
