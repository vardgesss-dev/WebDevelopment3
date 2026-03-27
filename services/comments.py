from fastapi import Depends

from core.exceptions import TaskNotFound
from repositories import CommentRepository, TaskRepository
from schemas import CommentCreateSchema


class CommentService:
    def __init__(
        self,
        repository: CommentRepository = Depends(),
        task_repository: TaskRepository = Depends(),
    ):
        self.repo = repository
        self.task_repo = task_repository

    def create_comment(self, task_id: int, payload: CommentCreateSchema, owner_id: int):
        self._get_task(task_id, owner_id)
        return self.repo.create(payload, task_id)

    def get_comments(self, task_id: int, owner_id: int):
        self._get_task(task_id, owner_id)
        return self.repo.get_all_by_task(task_id)

    def _get_task(self, task_id: int, owner_id: int):
        db_task = self.task_repo.get_by_id_and_owner(task_id, owner_id)
        if not db_task:
            raise TaskNotFound(task_id)

        return db_task
