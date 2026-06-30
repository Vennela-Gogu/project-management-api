def test_create_project(client):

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

    print(login.status_code)
    print(login.json())

    token = login.json()["access_token"]

    response = client.post(

        "/api/projects",

        headers={

            "Authorization": f"Bearer {token}"

        },

        json={

            "name": "Project 1",

            "description": "Testing"

        }

    )

    assert response.status_code == 201