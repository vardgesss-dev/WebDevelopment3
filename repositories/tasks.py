from fastapi import Depends
from sqlalchemy.orm import Session

from core.database import get_db
from models import Task
from schemas import TaskCreateSchema, TaskUpdateSchema


class TaskRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, payload: TaskCreateSchema, owner_id: int) -> Task:
        db_task = Task(**payload.model_dump(), owner_id=owner_id)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)

        return db_task

    def get_all_by_owner(self, owner_id: int) -> list[Task]:
        return self.db.query(Task).filter(Task.owner_id == owner_id).all()

    def get_by_id_and_owner(self, task_id: int, owner_id: int) -> Task | None:
        return (
            self.db.query(Task)
            .filter(Task.id == task_id, Task.owner_id == owner_id)
            .first()
        )

    def update(self, task: Task, payload: TaskUpdateSchema) -> Task:
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)

        self.db.commit()
        self.db.refresh(task)

        return task

    def delete(self, task: Task) -> None:
        self.db.delete(task)
        self.db.commit()
