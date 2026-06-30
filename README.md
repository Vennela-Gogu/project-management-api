# Project Management API

A RESTful Project Management API built with FastAPI, SQLAlchemy, PostgreSQL, JWT Authentication, and Docker.

The API allows users to register, log in, manage projects, and manage tasks while enforcing authentication and ownership-based authorization.

---

# Features

- User Registration
- JWT Authentication
- Password hashing using bcrypt
- Project CRUD operations
- Task CRUD operations
- Ownership-based authorization
- SQLAlchemy ORM
- PostgreSQL database
- Docker & Docker Compose support
- Automated unit and integration tests

---

# Tech Stack

- Python 3.14
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT
- Passlib (bcrypt)
- Docker
- Docker Compose
- Pytest

---

# Project Structure


project-management-api/
│
├── src/
│   ├── controllers/
│   ├── services/
│   ├── repositories/
│   ├── models/
│   ├── schemas/
│   ├── database/
│   ├── utils/
│   └── main.py
│
├── tests/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md


---

# Environment Variables

Create a `.env` file from `.env.example`.

Example:

env
DATABASE_URL=postgresql://postgres:postgres@db:5432/project_management
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=project_management


---

# Running with Docker
## clone the repository
   git clone https://github.com/Vennela-Gogu/project-management-api.git
   cd project-management-api

## Build and Start the containers

docker-compose up --build


The API will be available at

http://localhost:8000


---

# API Documentation

Swagger UI


http://localhost:8000/docs


ReDoc


http://localhost:8000/redoc


---

# Test User Credentials

Create a user using the registration endpoint.

Example credentials:


Email:
test@example.com

Password:
password123


Login using these credentials to receive a JWT access token.

---

# Authentication

Protected endpoints require:


Authorization: Bearer <JWT_TOKEN>


---

# API Endpoints

## Authentication

| Method | Endpoint |
|----------|--------------------------|
| POST | /api/auth/register |
| POST | /api/auth/login |

---

## Projects

| Method | Endpoint |
|----------|---------------------------|
| POST | /api/projects |
| GET | /api/projects |
| GET | /api/projects/{project_id} |
| PUT | /api/projects/{project_id} |
| DELETE | /api/projects/{project_id} |

---

## Tasks

| Method | Endpoint |
|----------|-------------------------------------------|
| POST | /api/projects/{project_id}/tasks |
| GET | /api/tasks/{task_id} |
| PUT | /api/tasks/{task_id} |
| DELETE | /api/tasks/{task_id} |

---

# Running Tests

Run all tests

python -m pytest -v


---

# Database

The application uses PostgreSQL.

Docker Compose automatically creates the database container and persists data using Docker volumes.

---

# Security

- Passwords are hashed using bcrypt.
- JWT authentication.
- Token expiration support.
- Ownership-based authorization.
- Protected API endpoints.

---

# Docker Commands

Build

docker-compose build

Run

docker-compose up

Stop

docker-compose down

Stop and remove volumes

docker-compose down -v


---

