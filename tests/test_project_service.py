from unittest.mock import MagicMock

import pytest

from fastapi import HTTPException

from src.services.project_service import ProjectService


def test_update_project_unauthorized():

    db = MagicMock()

    service = ProjectService(db)

    project = MagicMock()

    project.owner_id = 2

    service.project_repo.get_by_id = MagicMock(
        return_value=project
    )

    current_user = MagicMock()

    current_user.id = 1

    with pytest.raises(HTTPException):

        service.update_project(
            1,
            MagicMock(),
            current_user
        )