# RentFlow Africa

A cloud-based Property Management Platform built with FastAPI and PostgreSQL.

## Features

- User Authentication
- Property Management
- Tenant Management
- Rent Tracking
- Maintenance Requests
- Analytics Dashboard

## Authentication Endpoints

- `POST /auth/register` - create a new user account.
- `POST /auth/login` - authenticate and receive a JWT access token.
- `GET /auth/me` - retrieve the authenticated user's profile.

## Usage Examples

Register a new user:

```bash
curl -X POST http://127.0.0.1:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"fullname":"Test User","email":"test@example.com","password":"Password123!"}'
```

Login and receive a token:

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Password123!"}'
```

Call a protected endpoint with the token:

```bash
curl -X GET http://127.0.0.1:8000/auth/me \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

## API Documentation

Swagger UI is available at:

- `http://127.0.0.1:8000/docs`

Developer:
Mustapha Abubakar Ahmad