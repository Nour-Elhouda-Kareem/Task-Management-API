from fastapi import APIRouter, HTTPException, status

from schemas import TaskResponse, TaskCreate

from services import (
    get_all_tasks,
    get_task_by_id,
    create_task,
    update_task_by_id,
    delete_task_by_id
)


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


# ============================================================
# GET /tasks
# Get all tasks
# ============================================================

@router.get(
    "",
    response_model=list[TaskResponse]
)
def get_tasks():

    tasks = get_all_tasks()

    result = []

    for task in tasks:

        task_data = TaskResponse(
            id=task["id"],
            title=task["title"],
            description=task["description"],
            completed=task["completed"]
        )

        result.append(task_data)

    return result


# ============================================================
# GET /tasks/{task_id}
# Get one task by ID
# ============================================================

@router.get(
    "/{task_id}",
    response_model=TaskResponse
)
def get_task(task_id: int):

    task = get_task_by_id(task_id)

    if task is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return TaskResponse(
        id=task["id"],
        title=task["title"],
        description=task["description"],
        completed=task["completed"]
    )


# ============================================================
# POST /tasks
# Create a new task
# ============================================================

@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_task(task: TaskCreate):

    task_id = create_task(
        task.title,
        task.description,
        task.completed
    )

    new_task = get_task_by_id(task_id)

    return TaskResponse(
        id=new_task["id"],
        title=new_task["title"],
        description=new_task["description"],
        completed=new_task["completed"]
    )


# ============================================================
# PUT /tasks/{task_id}
# Update an existing task
# ============================================================

@router.put(
    "/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id: int,
    task: TaskCreate
):

    updated = update_task_by_id(
        task_id,
        task.title,
        task.description,
        task.completed
    )

    if updated == 0:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    updated_task = get_task_by_id(task_id)

    return TaskResponse(
        id=updated_task["id"],
        title=updated_task["title"],
        description=updated_task["description"],
        completed=updated_task["completed"]
    )


# ============================================================
# DELETE /tasks/{task_id}
# Delete a task
# ============================================================

@router.delete(
    "/{task_id}",
    status_code=status.HTTP_200_OK
)
def delete_task(task_id: int):

    deleted = delete_task_by_id(task_id)

    if deleted == 0:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "id": task_id
    }