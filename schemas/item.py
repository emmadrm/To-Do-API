from pydantic import BaseModel, ConfigDict, Field

class ItemCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

class ItemUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    done: bool | None = None

class ItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    done: bool
    todo_id: int

    