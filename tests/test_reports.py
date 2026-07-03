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


def test_search_assets():

    token = get_token()

    response = client.get(
        "/reports/search?search=LAP",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200