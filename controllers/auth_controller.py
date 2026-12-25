from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session

from database.connection import get_db
from services import auth_service
from services.auth_service import register_user
from schemas.user import UserCreate, UserResponse, UserLogin, TokenResponse

from fastapi.security import HTTPAuthorizationCredentials

router = APIRouter()

@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)

def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = register_user(db=db, username=user_data.username, password=user_data.password)
        return new_user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

@router.post("/auth/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)

def login(user_data: UserLogin, db: Session = Depends(get_db)):
    return auth_service.login(db=db, username=user_data.username, password=user_data.password)

@router.post("/auth/logout", status_code=status.HTTP_200_OK)
def logout(credentials: HTTPAuthorizationCredentials = Depends(auth_service.security), current_user = Depends(auth_service.get_current_user), db: Session = Depends (get_db)):
    return auth_service.logout(db=db,token=credentials.credentials)
