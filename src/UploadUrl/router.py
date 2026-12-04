from fastapi import APIRouter, BackgroundTasks
from src.UploadUrl.dtos import UploadRequest
from src.r2client import r2
from src.websocket_manager import manager
from src.RAG.embedding import embeddingDocs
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
                    "Key": f"{files.user_id}/{file}",
                    "ContentType": "application/pdf"
                },
                ExpiresIn=300
            )
        )
    print("url", url)
    return {
        "upload_url": url
    }

@upload_router.post('/start-embedding')
async def start_embedding(background_task: BackgroundTasks, user_id: int):
    await manager.send(user_id, {"status": "Embedding Started", "Progress": 10})
    background_task.add_task(embeddingDocs, user_id)
    return {
        "message": "Embedding Started!"
    }