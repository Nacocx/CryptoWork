from app import app


def test_login_and_access_me():
    client = app.test_client()
    login = client.post(
        "/api/login",
        json={"username": "alice", "password": "alice123"},
    )
    assert login.status_code == 200
    token = login.get_json()["token"]

    me = client.get("/api/me", headers={"Authorization": f"Bearer {token}"})
    data = me.get_json()

    assert me.status_code == 200
    assert data["user"]["sub"] == "alice"
    assert data["user"]["role"] == "admin"


def test_invalid_password_fails():
    client = app.test_client()
    response = client.post(
        "/api/login",
        json={"username": "alice", "password": "wrong"},
    )
    assert response.status_code == 401
    assert response.get_json()["ok"] is False


def test_tampered_token_fails():
    client = app.test_client()
    token = client.post(
        "/api/login",
        json={"username": "alice", "password": "alice123"},
    ).get_json()["token"]

    tampered = token[:-8] + "tampered"
    response = client.get("/api/me", headers={"Authorization": f"Bearer {tampered}"})

    assert response.status_code == 401
    assert response.get_json()["ok"] is False


def test_user_cannot_access_admin_api():
    client = app.test_client()
    token = client.post(
        "/api/login",
        json={"username": "bob", "password": "bob123"},
    ).get_json()["token"]

    response = client.get("/api/admin", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 403
    assert response.get_json()["ok"] is False
