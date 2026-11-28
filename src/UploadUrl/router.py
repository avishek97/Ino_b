from fastapi import APIRouter
from src.UploadUrl.dtos import UploadRequest
from src.r2client import r2
import os

upload_router = APIRouter()

@upload_router.post('/upload-url')
def upload_url(files: UploadRequest):
    url = []
    for file in files.filenames:
        url.append(
            r2.generate_presigned_url(
                ClientMethod = "put_object",
                Params = {
                    "Bucket": os.getenv("R2_BUCKET_NAME"),
                    "Key": file,
                    "ContentType": "application/pdf"
                },
                ExpiresIn=300
            )
        )
    print("url", url)
    return {
        "upload_url": url
    }
