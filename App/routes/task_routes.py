from fastapi import APIRouter

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    return [
        {"id": 1, "title": "Finish API setup", "status": "in progress"},
        {"id": 2, "title": "Test FastAPI docs", "status": "pending"}
    ]
