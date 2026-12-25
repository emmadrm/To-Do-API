from sqlalchemy.orm import Session
from repositories import todo_repository
from fastapi import HTTPException, status

def get_user_todos(db: Session, user_id: int):
    return todo_repository.get_todos_by_user(db=db, user_id=user_id)

def create_user_todo(db: Session, user_id: int, title: str):
    return todo_repository.create_todo_by_user(db=db, user_id=user_id, title=title)

def get_user_todo(db: Session, todo_id: int, user_id: int):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todo

def update_user_todo(db: Session, todo_id: int, user_id: int, title: str):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todo_repository.update_todo(db=db,todo=todo,title=title)

def delete_user_todo(db: Session, todo_id: int, user_id: int):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    todo_repository.delete_todo(db=db, todo=todo)
    return {"detail":"Todo deleted sucesfully"}

