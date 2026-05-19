import bcrypt
from jose import jwt
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import os

from models import User
from schemas import UserRegistration

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES"))
ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes = JWT_EXPIRE_MINUTES)
    to_encode.update({"exp" : expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def register_user(user : UserRegistration, db: Session):
    if user.password != user.re_enter_password:
        return None, "Passwords do not match"

    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        return None, "Email already registered"

    hashed = hash_password(user.password)
    new_user = User(name = user.name, email = user.email, hashed_password = hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user, None

def login_user(email: str, password: str, db : Session):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return None, "User does not exist"

    if not verify_password(password, user.hashed_password):
        return None, "Incorrect password"
    

    token = create_access_token(data = {"sub" : user.email})
    return token, None

