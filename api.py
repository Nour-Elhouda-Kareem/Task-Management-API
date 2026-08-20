from fastapi import FastAPI

from database import create_tables

from routers.tasks import router as tasks_router

create_tables()

app = FastAPI()

app.include_router(tasks_router)
