from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database.connection import get_db
from models.user import User
from schemas.item import ItemResponse, ItemCreate, ItemUpdate
from services.auth_service import get_current_user
from services import item_service

router = APIRouter(prefix="/todos",tags=["items"])

@router.get("/{todo_id}/items/{item_id}", response_model=ItemResponse)
def get_item(todo_id: int, item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return item_service.get_user_item(db=db, item_id=item_id, todo_id=todo_id, user_id=current_user.id)

@router.post("/{todo_id}/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(todo_id: int, item_data: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return item_service.create_user_item(db=db, todo_id=todo_id, user_id=current_user.id, title=item_data.title)

@router.put("/{todo_id}/items/{item_id}", response_model=ItemResponse, status_code=status.HTTP_200_OK)
def update_item(todo_id: int, item_id: int, item_data: ItemUpdate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return item_service.update_user_item(db=db, item_id=item_id, todo_id=todo_id, user_id=current_user.id, title=item_data.title, done=item_data.done)

@router.delete("/{todo_id}/items/{item_id}", status_code=status.HTTP_200_OK)
def delete_item(todo_id: int, item_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return item_service.delete_user_item(db=db, item_id=item_id, todo_id=todo_id, user_id=current_user.id)