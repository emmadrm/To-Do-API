from sqlalchemy.orm import Session
from models.todo import Todo

def get_todos_by_user(db: Session, user_id: int):
    return db.query(Todo).filter(Todo.created_by == user_id).all()

def create_todo_by_user(db: Session, user_id: int, title: str):
    new_todo = Todo(title=title, created_by=user_id)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

def update_todo(db: Session, todo: Todo, title:str):
    todo.title = title
    db.commit()
    db.refresh(todo)
    return todo

def get_todo_by_id(db: Session, todo_id: int, user_id: int):
    return db.query(Todo).filter(Todo.id == todo_id, Todo.created_by == user_id).first()

def delete_todo(db: Session, todo: Todo):
    db.delete(todo)
    db.commit()