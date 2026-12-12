
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Our task list
tasks = [
    {"id": 1, "title": "Learn Python", "completed": False},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Practice SQL", "completed": True}
]


# Helper function: Find a task using its ID
def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    # If task is not found, raise 404 error
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# API 1: Get one task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)


# API 2: Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int):
    task = find_task(task_id)

    task["completed"] = True

    return {
        "message": "Task updated successfully",
        "task": task
    }


# API 3: Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task = find_task(task_id)

    tasks.remove(task)

    return {
        "message": "Task deleted successfully",
        "task": task
    }
