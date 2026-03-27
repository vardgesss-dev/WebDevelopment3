import unittest
from unittest.mock import Mock

from schemas import TaskCreateSchema
from services.tasks import TaskService


class TaskServiceCreateTaskTestCase(unittest.TestCase):
    def test_create_task_calls_repository_with_payload_and_owner_id(self):
        repository = Mock()
        payload = TaskCreateSchema(title="Подготовить дз", description="Проверить сервис")
        expected_task = {"id": 1, "title": payload.title}
        repository.create.return_value = expected_task

        service = TaskService(repository=repository)

        result = service.create_task(payload, owner_id=42)

        repository.create.assert_called_once_with(payload, 42)
        self.assertEqual(result, expected_task)
