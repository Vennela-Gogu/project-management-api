from unittest.mock import MagicMock

import pytest

from fastapi import HTTPException

from src.services.task_service import TaskService


def test_create_task_invalid_owner():

    db = MagicMock()

    service = TaskService(db)

    project = MagicMock()

    project.owner_id = 2

    service.project_repo.get_by_id = MagicMock(
        return_value=project
    )

    current_user = MagicMock()

    current_user.id = 1

    with pytest.raises(HTTPException):

        service.create_task(
            1,
            MagicMock(),
            current_user
        )