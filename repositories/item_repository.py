from sqlalchemy.orm import Session
from models.item import Item

def get_item_by_id(db: Session, item_id:int, todo_id:int):
    return db.query(Item).filter(Item.id == item_id, Item.todo_id == todo_id).first()

def create_item(db: Session, todo_id:int, title:str):
    new_item = Item(title=title, todo_id=todo_id)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

def update_item(db: Session, item: Item, title:str | None = None, done:bool | None = None):
    if title is not None:
        item.title = title
    if done is not None:
        item.done = done
    db.commit()
    db.refresh(item)
    return item

def delete_item(db: Session, item: Item):
    db.delete(item)
    db.commit()