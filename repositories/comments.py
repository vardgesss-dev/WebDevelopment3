from fastapi import Depends
from sqlalchemy.orm import Session

from core.database import get_db
from models import Comment
from schemas import CommentCreateSchema


class CommentRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, payload: CommentCreateSchema, task_id: int) -> Comment:
        db_comment = Comment(**payload.model_dump(), task_id=task_id)
        self.db.add(db_comment)
        self.db.commit()
        self.db.refresh(db_comment)

        return db_comment

    def get_all_by_task(self, task_id: int) -> list[Comment]:
        return self.db.query(Comment).filter(Comment.task_id == task_id).all()
