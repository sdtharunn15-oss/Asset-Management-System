from conftest import client


def get_token():

    response = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "admin123"
        }
    )

    return response.json()["access_token"]


def test_get_allocations():

    token = get_token()

    response = client.get(
        "/allocations/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200