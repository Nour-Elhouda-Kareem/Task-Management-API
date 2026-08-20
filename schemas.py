from pydantic import BaseModel, Field

class TaskCreate(BaseModel):

    title: str = Field(min_length=1)

    # Description is optional, so the user can leave it empty.
    description: str | None = None

    # A new task is not completed by default.
    completed: bool = False

class TaskResponse(BaseModel):
    # The database generates the ID.
    id: int

    title: str
    description: str | None
    completed: bool   


# Python / API
# False / True

# SQLite
# 0 / 1