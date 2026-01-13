from fastapi import APIRouter, HTTPException
from app.models import TaskCreate, Task, TaskUpdate
from app import crud
from app.response_model import build_response
from app.utility import messages
from fastapi.responses import HTMLResponse

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])

@router.post("/", response_model=Task)
def create_task(task: TaskCreate):
    task_id, error = crud.create_task(task.model_dump())
    if not error:
        return build_response(data={**task.model_dump(), "id": task_id}, message = messages.TASK_CREATED, status = True, status_code=201, error= error)
    
    return build_response(data=None, message = messages.ERROR_MESSAGE, status = False, error = error, status_code=400)

@router.get("/", response_model=list[Task])
def get_tasks():
    tasks, error = crud.get_tasks()
    if not error:
        return build_response(data=tasks, message = messages.TASK_FETCHED, status = True, error = error, status_code=200)
    
    return build_response(data=None, message = messages.ERROR_MESSAGE, status = False, error = error, status_code=400)

@router.get('/{pk}', response_model=list[Task])
def get_task(pk:int):
    tasks, error = crud.get_tasks(pk)
    if not error:
        return build_response(data=tasks, message = messages.TASK_FETCHED, status = True, error = error, status_code=200)
    
    return build_response(data=None, message = messages.ERROR_MESSAGE, status = False, error = error, status_code=400)


@router.patch('/{pk}', response_model=list[Task])
def update_task(pk:int, task: TaskUpdate):
    tasks, error = crud.update_task(pk, task=task)
    if not error:
        return build_response(data=tasks, message = messages.TASK_UPDATED, status = True, error = error, status_code=200)
    
    return build_response(data=None, message = messages.ERROR_MESSAGE, status = False, error = error, status_code=400)


@router.delete('/{pk}')
def delete_task(pk):
    is_deleted, error = crud.delete_task(pk)
    if not error:
        return build_response(data=None, message = messages.TASK_DELETED, status = is_deleted,  error = error, status_code=200)
    
    return build_response(data=None, message = messages.ERROR_MESSAGE, status = False, error = error, status_code=400)