from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from config import *
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from models.user_model import User

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(data: dict):
    data_copy = data.copy()
    expires = datetime.now(timezone.utc) + timedelta(
        minutes=get_exp_time()
    )

    data_copy.update({'exp': expires})

    token = jwt.encode(
        data_copy,
        get_key(),
        algorithm=get_algorithm(),
    )
    return token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(
            token,
            get_key(),
            algorithms=[get_algorithm()]
        )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"}
        )
    user_id = int(payload["sub"])
    existing_user = db.scalar(
        select(User).where(User.id == user_id)
    )
    if existing_user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return existing_user