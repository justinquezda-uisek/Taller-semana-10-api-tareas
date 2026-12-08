from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Manager Api")
tasks = []

@app.get("/tasks")
def list_tasks():
    return tasks

class TaskCreate(BaseModel):
    title: str

@app.post("/tasks")
def create_task(data: TaskCreate):
    task = {
        "id": len(tasks) + 1,
        "title": data.title,
        "completed": False,
    }
    tasks.append(task)
    return task

@app.put("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise HTTPException(
        status_code=404,
        detail="Tarea no encontrada"
    )

@app.put("/tasks/{task_id}/reopen")
def reopen_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"] is False:
                return {
                    "message": "La tarea ya está pendiente",
                    "task": task
                }

            task["completed"] = False
            return task

    raise HTTPException(
        status_code=404,
        detail="Tarea no encontrada"
    )
