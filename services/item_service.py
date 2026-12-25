from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from repositories import item_repository
from repositories import todo_repository

def get_user_item(db: Session, item_id:int, todo_id:int, user_id:int):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    item = item_repository.get_item_by_id(db=db, item_id=item_id, todo_id=todo_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return item

def create_user_item(db: Session, todo_id:int, user_id:int, title:str):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return item_repository.create_item(db=db, todo_id=todo_id, title=title)

def update_user_item(db: Session, item_id:int, todo_id:int, user_id:int, title:str | None = None, done:bool | None = None):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    item = item_repository.get_item_by_id(db=db, item_id=item_id, todo_id=todo_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return item_repository.update_item(db=db, item=item, title=title, done=done)

def delete_user_item(db: Session, item_id:int, todo_id:int, user_id:int):
    todo = todo_repository.get_todo_by_id(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    item = item_repository.get_item_by_id(db=db, item_id=item_id, todo_id=todo_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    item_repository.delete_item(db=db, item=item)
    return {"detail": "Item deleted successfully"}