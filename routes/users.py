from fastapi import APIRouter, HTTPException, status, Response, Depends
from schemas.user import UserCreate, UserResponse, UserLogin, TokenResponse
from models.user_model import User
from security import hash_password, verify_password, create_access_token
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from security import oauth2_scheme
from fastapi.security import OAuth2PasswordRequestForm
from security import get_current_user

router = APIRouter()

@router.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User).where(User.email == user.email)
    )
    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="Email already registered")
    hashed_password_new = hash_password(user.password)
    new_user = User(name=user.name, email=user.email, hashed_password=hashed_password_new)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/users", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    users = db.scalars(
        select(User)).all()
    return users


@router.get("/users/me", response_model=UserResponse)
def get_me(current_user = Depends(get_current_user)):
    return current_user


@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User).where(User.id == user_id)
    )
    if existing_user:
        return existing_user
    raise HTTPException(status_code=404, detail="User not found")

@router.delete("/users/{user_id}", response_model=UserResponse)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    existing_user = db.scalar(
        select(User).where(User.id == user_id)
    )
    if existing_user:
        if current_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only delete your own profile"
            )
        db.delete(existing_user)
        db.commit()
        return existing_user
    raise HTTPException(status_code=404, detail="User not found")

@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    existing_user = db.scalar(
        select(User).where(User.id == user_id)
    )
    if existing_user:
        if current_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only update your own profile"
            )
        find_existing_email = db.scalar(
            select(User).where(User.email == user.email,
                               User.id != existing_user.id)
        )
        if find_existing_email:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="Email already registered")
        existing_user.name = user.name
        existing_user.email = user.email
        db.commit()
        return existing_user
    raise HTTPException(status_code=404, detail="User not found")

@router.post("/login", response_model=TokenResponse)
def login(user: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User).where(User.email == user.username)
    )

    if not existing_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    if not verify_password(user.password, existing_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    token = create_access_token({"sub": str(existing_user.id)})
    return {"access_token": token, "token_type": "bearer"}






