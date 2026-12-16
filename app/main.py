"""Простой сервер на FastAPI для контрольной работы по Git и GitHub Actions."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI CI Demo", version="1.0.0")


class TaskIn(BaseModel):
    title: str
    done: bool = False


class Task(TaskIn):
    id: int


tasks: dict[int, Task] = {}


@app.get("/")
def root() -> dict:
    return {"message": "Сервер FastAPI работает"}


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks() -> list[Task]:
    return list(tasks.values())


@app.post("/tasks", status_code=201)
def create_task(task: TaskIn) -> Task:
    new_id = max(tasks, default=0) + 1
    tasks[new_id] = Task(id=new_id, **task.model_dump())
    return tasks[new_id]


@app.get("/tasks/{task_id}")
def get_task(task_id: int) -> Task:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return tasks[task_id]


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    del tasks[task_id]
