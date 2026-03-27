from typing import List

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse

from dependency import CurrentUserDep
from schemas import (
    CommentCreateSchema,
    CommentInfoSchema,
    TaskCreateSchema,
    TaskInfoSchema,
    TaskUpdateSchema,
)
from services import CommentService, TaskService


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_task(
        payload: TaskCreateSchema,
        current_user: CurrentUserDep,
        service: TaskService = Depends()
) -> TaskInfoSchema:
    return service.create_task(payload, current_user.id)


@router.get("/")
def get_tasks(
        current_user: CurrentUserDep,
        service: TaskService = Depends()
) -> List[TaskInfoSchema]:
    return service.get_tasks(current_user.id)


@router.get("/{task_id}")
def get_task(
        task_id: int,
        current_user: CurrentUserDep,
        service: TaskService = Depends()
) -> TaskInfoSchema:
    return service.get_task(task_id, current_user.id)


@router.patch("/{task_id}")
def update_task(
        task_id: int,
        payload: TaskUpdateSchema,
        current_user: CurrentUserDep,
        service: TaskService = Depends()
) -> TaskInfoSchema:
    return service.update_task(task_id, payload, current_user.id)


@router.delete("/{task_id}")
def delete_task(
        task_id: int,
        current_user: CurrentUserDep,
        service: TaskService = Depends()
) -> JSONResponse:
    service.delete_task(task_id, current_user.id)

    return JSONResponse({"message": "Задача удалена"}, status_code=status.HTTP_200_OK)


@router.post("/{task_id}/comments", status_code=status.HTTP_201_CREATED)
def create_comment(
        task_id: int,
        payload: CommentCreateSchema,
        current_user: CurrentUserDep,
        service: CommentService = Depends()
) -> CommentInfoSchema:
    return service.create_comment(task_id, payload, current_user.id)


@router.get("/{task_id}/comments")
def get_comments(
        task_id: int,
        current_user: CurrentUserDep,
        service: CommentService = Depends()
) -> List[CommentInfoSchema]:
    return service.get_comments(task_id, current_user.id)
