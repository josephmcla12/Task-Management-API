from fastapi import FastAPI
from app.routes.task_routes import router as task_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Management API is running"}

app.include_router(task_router)
