from src.login.dtos import LoginScheme
from sqlalchemy.orm import Session
from src.model import UserModel
from src.helper import verifyPassword, create_jwt

def login_user(details: LoginScheme, db: Session):
    data = {}
    user = details.model_dump()
    result = db.query(UserModel).filter(user['email'] == UserModel.email).first()
    isPassword = verifyPassword(user['password'], result.password)
    if isPassword:
        data = {"id": result.id, "email": result.email}
        token = create_jwt(data)
        return {"status": 200, "message": "Logged In ", "id": result.id, "token": token}
    else:
        return {"status": 401, "message": "Error in login"}