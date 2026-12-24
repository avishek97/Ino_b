from src.signup.dtos import UserSchema
from sqlalchemy.orm import Session
from src.model import UserModel
from src.helper import hashPassword

def user_signup(details: UserSchema, db: Session):
    user_data = details.model_dump()
    hased_password = hashPassword(user_data['password'])
    new_user = UserModel(name = user_data['name'], email = user_data['email'], password = hased_password, role = user_data["role"])
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"status": 200, "message": "User Signup "}