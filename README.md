```
this is the flow of project:

FastAPI Upload
       ↓
    MinIO
       ↓
 Event Trigger
       ↓
 Python Worker
       ↓
 PostgreSQL / DuckDB
 ```

1. write docker compose file for minio
2. configure the minio. now we have local local s3 comaptible storrage

3. Now we create a bucket for storage


built a mini cloud storage platform inspired by AWS S3, but running completely on local machine using open-source tools.
Main technology here is MinIO, which acts like a local version of AWS S3.


