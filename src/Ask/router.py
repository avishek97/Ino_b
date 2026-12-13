from fastapi import APIRouter
from src.Ask.dtos import AskModel
from src.Ask.controller import ask_controller

ask_router = APIRouter()

@ask_router.post('/ask')
def ask(userQuery: AskModel):
    print("tiwari", userQuery.userId, userQuery.query)
    stream = ask_controller(userQuery)
    return stream