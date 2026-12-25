from fastapi import FastAPI

from database.connection import Base, engine

from models.todo import Todo
from models.user import User
from models.item import Item
from models.revoked_token import RevokedToken

from controllers.auth_controller import router as auth_router

from controllers.todo_controller import router as todo_router
from controllers.item_controller import router as item_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="To do API",
    description="B part of the assignment",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(todo_router)
app.include_router(item_router)

@app.get("/")
def home():
    return {"message": "To do API works!"}