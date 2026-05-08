import hashlib
from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str):
    # Pre-hash with SHA-256 to handle long passwords and maintain consistency
    sha_hash = hashlib.sha256(plain_password.encode()).hexdigest()
    return pwd_context.verify(sha_hash, hashed_password)

def get_password_hash(password: str):
    sha_hash = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(sha_hash)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)