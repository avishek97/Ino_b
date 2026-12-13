from pydantic import BaseModel

class AskModel(BaseModel):
    userId: int
    query: str