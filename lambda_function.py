import json
import boto3

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:4566",
    region_name="us-east-1"
)
table = dynamodb.Table("NotasFiscais")

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    region_name="us-east-1"
)

def lambda_handler(event, context):
    # Percorre cada registro de S3
    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        
        # Busca o arquivo no S3
        obj = s3.get_object(Bucket=bucket, Key=key)
        data = json.loads(obj["Body"].read().decode("utf-8"))
        
        # Insere cada registro do JSON no DynamoDB
        for item in data.get("records", []):
            table.put_item(Item=item)
    
    return {"statusCode": 200, "body": "Processado com sucesso!"}
