from fastapi import Depends

from core.exceptions import TaskNotFound
from repositories import TaskRepository
from schemas import TaskCreateSchema, TaskUpdateSchema


class TaskService:
    def __init__(self, repository: TaskRepository = Depends()):
        self.repo = repository

    def create_task(self, payload: TaskCreateSchema, owner_id: int):
        return self.repo.create(payload, owner_id)

    def get_tasks(self, owner_id: int):
        return self.repo.get_all_by_owner(owner_id)

    def get_task(self, task_id: int, owner_id: int):
        db_task = self.repo.get_by_id_and_owner(task_id, owner_id)
        if not db_task:
            raise TaskNotFound(task_id)

        return db_task

    def update_task(self, task_id: int, payload: TaskUpdateSchema, owner_id: int):
        db_task = self.get_task(task_id, owner_id)
        return self.repo.update(db_task, payload)

    def delete_task(self, task_id: int, owner_id: int):
        db_task = self.get_task(task_id, owner_id)
        self.repo.delete(db_task)
