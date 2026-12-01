# Blog Project – Django REST Framework API

## Project Overview
A Blog API built with Django REST Framework (DRF), using Djoser and Simple JWT for user authentication.

## Authentication API

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/users/` | Register a new user |
| POST | `/auth/jwt/create/` | Login and generate JWT tokens |
| POST | `/auth/jwt/refresh/` | Generate a new access token |
| POST | `/auth/jwt/verify/` | Verify JWT token |
| GET | `/auth/users/me/` | Get current authenticated user profile |

## Blog API

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/blogs/` | Get all blogs |
| POST | `/blogs/` | Create a new blog |
| GET | `/blogs/{id}/` | Get a single blog |
| PUT | `/blogs/{id}/` | Update a blog |
| PATCH | `/blogs/{id}/` | Partially update a blog |
| DELETE | `/blogs/{id}/` | Delete a blog |

## Category API

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/categorys/` | Get all categories |
| POST | `/categorys/` | Create a category |
| GET | `/categorys/{id}/` | Get a single category |
| PUT | `/categorys/{id}/` | Update a category |
| PATCH | `/categorys/{id}/` | Partially update a category |
| DELETE | `/categorys/{id}/` | Delete a category |

## JWT Authentication

After login, you will receive:

- Access Token
- Refresh Token

For protected APIs, send the access token in the request header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## User Registration Example

**POST** `/auth/users/`

```json
{
    "email": "towfik@example.com",
    "password": "YourStrongPassword123"
}
```

> Add `username` or other required fields if your custom User Model requires them.

## User Login Example

**POST** `/auth/jwt/create/`

```json
{
    "email": "towfik@example.com",
    "password": "YourStrongPassword123"
}
```

## JWT Refresh Example

**POST** `/auth/jwt/refresh/`

```json
{
    "refresh": "YOUR_REFRESH_TOKEN"
}
```

## API Documentation

- Swagger UI: `http://127.0.0.1:8000/swagger/`
- ReDoc: `http://127.0.0.1:8000/redoc/`

## Technologies Used

- Python
- Django
- Django REST Framework
- Djoser
- Simple JWT
- SQLite

## Run Project

```bash
# Activate virtual environment
source vlog_env/Scripts/activate

# Install dependencies
pip install django djangorestframework djoser djangorestframework-simplejwt

# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Run development server
python manage.py runserver
```
