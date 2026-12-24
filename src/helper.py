from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timezone, timedelta
import os
from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/login')
encrypt = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hashPassword(password: str):
    hased_password = encrypt.hash(password)
    return hased_password

def verifyPassword(password: str, hashedPassword: str):
    isPassword = encrypt.verify(password, hashedPassword)
    return isPassword

def create_jwt(data: dict):
    to_encrypt = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encrypt.update({'exp': expire})

    encoded_jwt = jwt.encode(
        to_encrypt,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt

def decode_jwt(token: str):
    try:
        decodeToken = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=ALGORITHM
        )
        user = decodeToken.get("sub")

        if user is None:
            raise HTTPException(
                status_code=401,
                detail="Access denied, Invalid token"
            )
        return user
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token Expired"
        )
