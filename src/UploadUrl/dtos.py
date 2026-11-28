from pydantic import BaseModel
class UploadRequest(BaseModel):
    filenames: list[str]
