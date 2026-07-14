"""
Task API — a small CRUD API for managing a to-do list.
Built with FastAPI. Data lives in memory only (resets when the server restarts).

Run with:
    uvicorn main:app --reload
Then open http://localhost:8000/docs for Swagger UI.
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator
from typing import Optional, List

app = FastAPI(
    title="Task API",
    version="1.0",
    description="A tiny in-memory CRUD API for managing tasks.",
)


# FastAPI returns 422 for invalid request bodies by default. The assignment
# asks for 400 ("Bad Request") instead, so we convert it here in one place.
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = [e["msg"] for e in exc.errors()]
    return JSONResponse(status_code=400, content={"error": "; ".join(errors)})


# HTTPException defaults to {"detail": ...}; the spec asks for {"error": ...}.
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

# ---------------------------------------------------------------------------
# "Database" — just a Python list living in memory. Restart the server and
# it resets to the seed data below. That's expected (see the README note
# on the "mortality experiment").
# ---------------------------------------------------------------------------

SEED_TASKS = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Write README", "done": False},
    {"id": 3, "title": "Push to GitHub", "done": True},
]

tasks: List[dict] = [dict(t) for t in SEED_TASKS]
next_id: int = max(t["id"] for t in tasks) + 1


# ---------------------------------------------------------------------------
# Request/response models. Pydantic validates incoming JSON automatically —
# this is what gives us 400 errors for free when required fields are missing.
# ---------------------------------------------------------------------------

class TaskCreate(BaseModel):
    title: str
    done: bool = False

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("title must not be empty")
        return v


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("title must not be empty")
        return v


# ---------------------------------------------------------------------------
# Stage 1 — root and health endpoints
# ---------------------------------------------------------------------------

@app.get("/", summary="API info")
def read_root():
    """Describes what this API is and lists its main endpoints."""
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks", "/tasks/{id}", "/health", "/stats", "/reset"],
    }


@app.get("/health", summary="Health check")
def health_check():
    """Used to confirm the server is alive — the same pattern real services use."""
    return {"status": "ok"}


# ---------------------------------------------------------------------------
# Stage 2 — Read
# ---------------------------------------------------------------------------

@app.get("/tasks", summary="List tasks (optionally filtered)")
def list_tasks(done: Optional[bool] = None, search: Optional[str] = None):
    """
    Returns all tasks.
    Optional query params (bonus extras):
      - done=true/false -> only tasks matching that done state
      - search=word      -> only tasks whose title contains that word
    """
    result = tasks
    if done is not None:
        result = [t for t in result if t["done"] == done]
    if search:
        result = [t for t in result if search.lower() in t["title"].lower()]
    return result


@app.get("/tasks/{task_id}", summary="Get one task")
def get_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


# ---------------------------------------------------------------------------
# Stage 3 — Create
# ---------------------------------------------------------------------------

@app.post("/tasks", status_code=201, summary="Create a task")
def create_task(new_task: TaskCreate):
    global next_id
    task = {"id": next_id, "title": new_task.title, "done": new_task.done}
    tasks.append(task)
    next_id += 1
    return task


# ---------------------------------------------------------------------------
# Stage 4 — Update & Delete
# ---------------------------------------------------------------------------

@app.put("/tasks/{task_id}", summary="Update a task")
def update_task(task_id: int, changes: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            if changes.title is not None:
                t["title"] = changes.title
            if changes.done is not None:
                t["done"] = changes.done
            return t
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            tasks.pop(i)
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


# ---------------------------------------------------------------------------
# ★ Optional extras
# ---------------------------------------------------------------------------

@app.get("/stats", summary="Task counts (bonus)")
def stats():
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    return {"total": total, "done": done, "open": total - done}


@app.post("/reset", summary="Reset to seed data (bonus)")
def reset():
    global tasks, next_id
    tasks = [dict(t) for t in SEED_TASKS]
    next_id = max(t["id"] for t in tasks) + 1
    return {"message": "Tasks reset to seed data", "tasks": tasks}
