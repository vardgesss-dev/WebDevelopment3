import unittest
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from dependency import get_current_user
from core.database import Base, get_db
from main import app
from models import Task, User


class CreateTaskIntegrationTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db_path = Path(__file__).resolve().parent / "test_task_manager.db"
        cls.db_path.unlink(missing_ok=True)
        cls.engine = create_engine(
            f"sqlite:///{cls.db_path}",
            connect_args={"check_same_thread": False},
        )
        cls.TestingSessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=cls.engine,
        )

        Base.metadata.create_all(bind=cls.engine)

        with cls.TestingSessionLocal() as db:
            user = User(
                username="tester",
                email="tester@example.com",
                hashed_password="hashed-password",
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            cls.user_id = user.id

        def override_get_db():
            db = cls.TestingSessionLocal()
            try:
                yield db
            finally:
                db.close()

        def override_current_user():
            return User(
                id=cls.user_id,
                username="tester",
                email="tester@example.com",
                hashed_password="hashed-password",
            )

        app.dependency_overrides[get_db] = override_get_db
        app.dependency_overrides[get_current_user] = override_current_user
        cls.client = TestClient(app)

    @classmethod
    def tearDownClass(cls):
        cls.client.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=cls.engine)
        cls.engine.dispose()
        cls.db_path.unlink(missing_ok=True)

    def setUp(self):
        with self.TestingSessionLocal() as db:
            db.query(Task).delete()
            db.commit()

    def test_create_task_returns_created_task_and_saves_it_to_database(self):
        response = self.client.post(
            "/v1/tasks/",
            json={
                "title": "Сделать интеграционный тест",
                "description": "Проверить создание задачи через API",
            },
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.json(),
            {
                "id": 1,
                "title": "Сделать интеграционный тест",
                "description": "Проверить создание задачи через API",
                "is_done": False,
                "owner_id": self.user_id,
            },
        )

        with self.TestingSessionLocal() as db:
            task = db.query(Task).one()

        self.assertEqual(task.title, "Сделать интеграционный тест")
        self.assertEqual(task.description, "Проверить создание задачи через API")
        self.assertFalse(task.is_done)
        self.assertEqual(task.owner_id, self.user_id)
