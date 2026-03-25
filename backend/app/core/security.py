from datetime import datetime, timedelta
import jwt
from passlib.context import CryptContext
from core.config import SECRET_KEY

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def create_token(data: dict):
    data.update({"exp": datetime.now() + timedelta(hours=1)})
    return jwt.encode(data, SECRET_KEY, algorithm="HS256")