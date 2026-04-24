# Task Management API

Simple Django REST API to manage personal tasks.

## Features

- Register and login
- JWT authentication
- Create task
- Get all tasks for logged in user
- Get one task by id
- Filter tasks by `status` and `due_date`
- Validation for empty title and past due date
- Users can access only their own tasks

## Tech Stack

- Django
- Django REST Framework
- djangorestframework-simplejwt
- SQLite

## Run Locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Server runs on: `http://127.0.0.1:8000`

## Admin panel

- URL: `http://127.0.0.1:8000/admin/`
- Username: `admin`
- Password: `admin123`

## Endpoints

Auth:
- `POST /api/register/`
- `POST /api/login/`

Tasks (requires token):
- `POST /api/tasks/`
- `GET /api/tasks/`
- `GET /api/tasks/<id>/`

## Sample requests

Register:

```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "admin12345"
}
```

Login:

```json
{
  "username": "john",
  "password": "admin12345"
}
```

Create task:

```json
{
  "title": "Finish assignment",
  "description": "Submit API project",
  "due_date": "2026-04-30"
}
```

For protected APIs use:
`Authorization: Bearer <access_token>`
