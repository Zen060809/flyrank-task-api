
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, StrictBool, StrictStr


app = FastAPI(
    title="Task API",
    description="A simple CRUD API built with FastAPI.",
    version="1.0"
)


# Request models
class CreateTaskRequest(BaseModel):
    title: Optional[StrictStr] = None

    class Config:
        extra = "forbid"


class UpdateTaskRequest(BaseModel):
    title: Optional[StrictStr] = None
    done: Optional[StrictBool] = None

    class Config:
        extra = "forbid"


# Convert FastAPI validation errors into HTTP 400
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content={"error": "Invalid request body"}
    )


# In-memory task storage
tasks = [
    {"id": 1, "title": "Learn Python", "done": False},
    {"id": 2, "title": "Build a FastAPI server", "done": False},
    {"id": 3, "title": "Complete FlyRank assignment", "done": True}
]


# Stage 1: Root endpoint
@app.get("/")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


# Stage 1: Health endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# Stage 2: Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Stage 2: Get one task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


# Stage 3: Create a new task
@app.post("/tasks", status_code=201)
def create_task(data: CreateTaskRequest):

    if not isinstance(data.title, str) or not data.title.strip():
        return JSONResponse(
            status_code=400,
            content={"error": "Title is required"}
        )

    new_id = max(task["id"] for task in tasks) + 1

    new_task = {
        "id": new_id,
        "title": data.title.strip(),
        "done": False
    }

    tasks.append(new_task)

    return JSONResponse(
        status_code=201,
        content=new_task
    )


# Stage 4: Update an existing task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, data: UpdateTaskRequest):

    task = None

    for item in tasks:
        if item["id"] == task_id:
            task = item
            break

    if task is None:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {task_id} not found"}
        )

    if not data.model_fields_set:
        return JSONResponse(
            status_code=400,
            content={"error": "Invalid request body"}
        )

    if "title" in data.model_fields_set:
        if not isinstance(data.title, str) or not data.title.strip():
            return JSONResponse(
                status_code=400,
                content={"error": "Title cannot be empty"}
            )

    if "done" in data.model_fields_set:
        if not isinstance(data.done, bool):
            return JSONResponse(
                status_code=400,
                content={"error": "Done must be true or false"}
            )

    if "title" in data.model_fields_set:
        task["title"] = data.title.strip()

    if "done" in data.model_fields_set:
        task["done"] = data.done

    return task


# Stage 4: Delete an existing task
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )
