
from fastapi import FastAPI

from app.routers import users, tasks

app = FastAPI(
    title="TaskFlow API",
    description="A Task Management API",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to TaskFlow API",
        "status": "Running"
    }
