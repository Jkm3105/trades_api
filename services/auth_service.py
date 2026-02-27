from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from models import storage

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)
bearer_scheme = HTTPBearer()

# Pre-hashed passwords to avoid startup error
USERS_DB = {
    "admin": "$2b$12$rhFuTuH7VEnrxAt283cvnefiRkkJ/GlQv63ZnqB76H11IWfBbiQaq",
    "guest": "$2b$12$.Od6VewHVNp6yY64olH.IutpJCWxhgNHNWgW0c6W9RTFUbGDvWELy",
}

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def authenticate_user(username: str, password: str):
    hashed = USERS_DB.get(username)
    if not hashed or not verify_password(password, hashed):
        return None
    return username

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> dict:
    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        session_id: str = payload.get("session_id")
        if not username or not session_id:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    session = storage.get_session(session_id)
    if not session:
        raise credentials_exception

    return {"username": username, "session_id": session_id}