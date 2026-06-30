def test_register(client):

    response = client.post(

        "/api/auth/register",

        json={

            "email": "test@example.com",

            "password": "password123"

        }

    )

    assert response.status_code == 201


def test_login(client):

    client.post(

        "/api/auth/register",

        json={

            "email": "test@example.com",

            "password": "password123"

        }

    )

    response = client.post(
        "/api/auth/login",
        data={
            "username": "test@example.com",
            "password": "password123"
        }
    )
    print(response.status_code)
    print(response.json())

    assert response.status_code == 200

    assert "access_token" in response.json()