import sys
import os
import uuid
from fastapi.testclient import TestClient

# Ensure project root is importable when run as a script
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from main import app

client = TestClient(app)


def run():
    # Debug: list registered routes
    print('Registered routes:')
    for r in app.routes:
        try:
            print(type(r).__name__, getattr(r, 'path', None), getattr(r, 'name', None))
        except Exception:
            print(type(r).__name__)

    # Inspect module-level router
    try:
        import app.routers.auth as auth_mod
        print('Auth router routes:', len(auth_mod.router.routes))
        print([getattr(rr, 'path', None) for rr in auth_mod.router.routes])
    except Exception as e:
        print('Failed to inspect auth router:', e)

    email = f"test{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass!23"

    print('Registering user:', email)
    resp = client.post(
        "/auth/register",
        json={"fullname": "Runner Test User", "email": email, "password": password},
    )
    print('Register status:', resp.status_code, resp.text)
    if resp.status_code != 200:
        print('REGISTER FAILED')
        return 1

    print('Logging in')
    resp2 = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    print('Login status:', resp2.status_code, resp2.text)
    if resp2.status_code != 200:
        print('LOGIN FAILED')
        return 1

    token = resp2.json().get("access_token")
    if not token:
        print('NO TOKEN')
        return 1

    print('Fetching /auth/me')
    resp3 = client.get(
        "/auth/me", headers={"Authorization": f"Bearer {token}"}
    )
    print('Me status:', resp3.status_code, resp3.text)
    if resp3.status_code != 200:
        print('ME FAILED')
        return 1

    print('ALL PASSED')
    return 0


if __name__ == '__main__':
    code = run()
    sys.exit(code)
