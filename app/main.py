from fastapi import FastAPI, UploadFile, File
from minio import Minio

app = FastAPI()

client = Minio(
    "127.0.0.1:9000",
    access_key="admin",
    secret_key="password123",
    secure=False
)

BUCKET_NAME = "demo-bucket"


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    contents = await file.read()

    with open(file.filename, "wb") as f:
        f.write(contents)

    client.fput_object(
        BUCKET_NAME,
        file.filename,
        file.filename
    )

    return {
        "message": "uploaded",
        "file": file.filename
    }