from minio import Minio

client = Minio(
    "127.0.0.1:9000",
    access_key="admin",
    secret_key="password123",
    secure=False
)

bucket_name = "demo-bucket"

if not client.bucket_exists(bucket_name):
    client.make_bucket(bucket_name)
    print("Bucket created")
else:
    print("Bucket already exists")