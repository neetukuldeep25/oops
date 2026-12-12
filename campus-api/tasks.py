
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

tasks = [
    {"id": 1, "title": "Learn Python", "completed": False},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Practice SQL", "completed": True}
]


# Custom exception class
class TaskNotFound(Exception):
    pass


# One central handler for TaskNotFound
@app.exception_handler(TaskNotFound)
async def task_not_found_handler(request: Request, exc: TaskNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "message": "Task not found",
            "task_id": exc.args[0]
        }
    )


# Helper function
def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise TaskNotFound(task_id)


# GET API
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)


# PUT API
@app.put("/tasks/{task_id}")
def update_task(task_id: int):
    task = find_task(task_id)
    task["completed"] = True

    return {
        "message": "Task updated",
        "task": task
    }


# DELETE API
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task = find_task(task_id)
    tasks.remove(task)

    return {
        "message": "Task deleted",
        "task": task
    }

