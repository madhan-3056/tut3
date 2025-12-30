from pydantic import BaseModel, ConfigDict
from typing import Optional

class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: int = 1


class TodoCreate(TodoBase):
    pass


class Todo(TodoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
