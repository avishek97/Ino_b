from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.signup.router import signup_router
from src.login.router import user_login
from src.db import Base, engine
from src.websockets import socketConnection
from src.UploadUrl.router import upload_router
from src.Ask.router import ask_router

Base.metadata.create_all(engine)
def main():
    print("Hello from ino!")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(signup_router)
app.include_router(user_login)
app.include_router(socketConnection)
app.include_router(upload_router)
app.include_router(ask_router)
