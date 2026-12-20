from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.signup.router import signup_router
from src.login.router import user_login
from src.db import Base, engine
from src.websockets import socketConnection
from src.UploadUrl.router import upload_router
from src.Ask.router import ask_router
from sqlalchemy import text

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

@app.get("/test-db")
def test_db():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), version()")
        )
        row = result.fetchone()

    return {
        "status": "connected",
        "database": row[0],
        "version": row[1]
    }

@app.get("/test-vector")
def test_vector():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT
                    '[1,2,3]'::vector AS sample_vector,
                    '[1,2,4]'::vector <=> '[1,2,4]'::vector
                    AS cosine_distance
            """)
        )

        row = result.fetchone()

    return {
        "status": "pgvector working",
        "sample_vector": str(row[0]),
        "cosine_distance": float(row[1])
    }

app.include_router(signup_router)
app.include_router(user_login)
app.include_router(socketConnection)
app.include_router(upload_router)
app.include_router(ask_router)
