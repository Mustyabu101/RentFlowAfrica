import uuid

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_register_login_and_me_flow():
    email = f"test{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass!23"

    # Register
    resp = client.post(
        "/auth/register",
        json={"fullname": "CI Test User", "email": email, "password": password},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["email"] == email

    # Login
    resp2 = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    assert resp2.status_code == 200
    token = resp2.json().get("access_token")
    assert token is not None

    # Me
    resp3 = client.get(
        "/auth/me", headers={"Authorization": f"Bearer {token}"}
    )
    assert resp3.status_code == 200
    me = resp3.json()
    assert me["email"] == email


def test_login_with_wrong_password_fails():
    email = f"test{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass!23"

    # Register
    client.post(
        "/auth/register",
        json={"fullname": "CI Test User", "email": email, "password": password},
    )

    # Wrong password
    resp = client.post(
        "/auth/login",
        json={"email": email, "password": "bad-password"},
    )
    assert resp.status_code == 401
