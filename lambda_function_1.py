import boto3
import base64
import json

s3 = boto3.client('s3')
runtime = boto3.client("sagemaker-runtime")
endpoint_name = "image-classification-2025-09-28-20-27-07-944"

def lambda_handler(event, context):
    """
    Fucntino to run inference on an image
        {
        "s3_bucket": MY_BUCKET_NAME,
        "s3_key": "test/bicycle_s_000513.png"
        }
    
    """
    
    # Get the s3 address from the Step Function event input
    bucket = event["s3_bucket"]
    key = event["s3_key"]
    local_path = "/tmp/image.png"
    
    # Download the data from s3 to /tmp/image.png
    s3.download_file(bucket, key, local_path)
    
    # We read the data from a file
    with open(local_path, "rb") as f:
        img_bytes = f.read()

    resp = runtime.invoke_endpoint(
        EndpointName=endpoint_name,
        ContentType="image/png",        # or "image/jpeg" if JPEG
        Accept="application/json",
        Body=img_bytes
    )

    # Parse result
    result_bytes = resp["Body"].read()
    try:
        result = json.loads(result_bytes)
    except Exception:
        result = result_bytes.decode("utf-8", errors="replace")

    return {
        'statusCode': 200,
        'body': {
            "s3_bucket": bucket,
            "s3_key": key,
            "inferences": [result]
        }
    }