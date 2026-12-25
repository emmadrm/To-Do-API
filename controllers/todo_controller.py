from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from services import todo_service
from database.connection import get_db
from schemas.todo import TodoResponse, TodoCreate, TodoUpdate
from models.user import User
from services.auth_service import get_current_user

router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("/", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_service.get_user_todos(db=db, user_id=current_user.id)

@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(todo_data: TodoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_service.create_user_todo(db=db, user_id=current_user.id, title=todo_data.title)

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_service.get_user_todo(db=db, todo_id=todo_id, user_id=current_user.id)

@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo_data: TodoUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return todo_service.update_user_todo(db=db, todo_id=todo_id, user_id=current_user.id, title=todo_data.title)

@router.delete("/{todo_id}", status_code=status.HTTP_200_OK)
def delete_todo(todo_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
   return todo_service.delete_user_todo(db=db, todo_id=todo_id, user_id=current_user.id)


