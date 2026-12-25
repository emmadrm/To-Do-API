
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from database.connection import get_db

from datetime import timedelta,datetime,timezone
import jwt

from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

from repositories import user_repository
from repositories.user_repository import get_user_by_username, create_user
from repositories.revoked_token_repository import is_token_revoked, add_revoked_token

import hashlib

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)

def register_user(db: Session, username: str, password: str):
    existing_user = get_user_by_username(db, username)
    if existing_user:
        raise ValueError("Username already exists")

    hashed_password = hash_password(password)
    new_user = create_user(db, username, hashed_password)
    return new_user

def create_access_token(user_id:int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user_id),
        "exp": expire
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def login(db: Session, username: str, password: str):
    user = user_repository.get_user_by_username(db, username)

    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid username"
        )

    if not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid password"
        )

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

security = HTTPBearer(auto_error=False)

def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(security), db: Session = Depends(get_db)):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = credentials.credentials

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    if is_token_revoked(db, token_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has been revoked",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms= [ALGORITHM])
        user_id = int(payload.get("sub"))
    except (jwt.InvalidTokenError, TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user = user_repository.get_user_by_id(db, user_id)
   
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user

def logout(db: Session, token:str):
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

    expires_at= datetime.fromtimestamp(payload["exp"],tz=timezone.utc)

    add_revoked_token(db=db,token_hash=token_hash,expires_at=expires_at)

    return {"message":"Succesfully logged out"}