# Task Management API

A RESTful API for managing tasks, built with Python, FastAPI, and SQLite.

## Features

- Create a new task
- Get all tasks
- Get a task by ID
- Update a task
- Delete a task
- Request validation using Pydantic
- HTTP status codes for successful and failed operations
- SQLite database
- Layered project architecture

## Technologies

- Python
- FastAPI
- Pydantic
- SQLite
- Uvicorn
- Git & GitHub

## Project Structure

```text
Task Management API/
│
├── api.py
├── database.py
├── schemas.py
├── services.py
├── requirements.txt
├── .gitignore
│
└── routers/
    ├── __init__.py
    └── tasks.py