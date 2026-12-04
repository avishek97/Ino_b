from pydantic import BaseModel
class UploadRequest(BaseModel):
    filenames: list[str]
    user_id: int
