def test_create_task(client):

    client.post(

        "/api/auth/register",

        json={

            "email": "test@example.com",

            "password": "password123"

        }

    )

    login = client.post(
        "/api/auth/login",
        data={
            "username": "test@example.com",
            "password": "password123"
        }
    )

    token = login.json()["access_token"]

    project = client.post(

        "/api/projects",

        headers={

            "Authorization": f"Bearer {token}"

        },

        json={

            "name": "Demo",

            "description": "Demo"

        }

    )

    project_id = project.json()["id"]

    response = client.post(

        f"/api/projects/{project_id}/tasks",

        headers={

            "Authorization": f"Bearer {token}"

        },

        json={

            "title": "Task 1",

            "description": "Testing",

            "status": "TODO"

        }

    )

    assert response.status_code == 201