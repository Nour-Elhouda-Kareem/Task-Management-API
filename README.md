# Task Management API

A RESTful API for managing tasks, built with Python, FastAPI, and SQLite.

## Features

- Create a new task
- Retrieve all tasks
- Retrieve a task by ID
- Update an existing task
- Delete a task
- Request validation using Pydantic
- Appropriate HTTP status codes and error handling
- SQLite database for data storage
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
```

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/Nour-Elhouda-Kareem/Task-Management-API.git
```

2. Navigate to the project directory:

```bash
cd Task-Management-API
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the API

Start the development server:

```bash
python -m uvicorn api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example Request

Create a new task:

```json
{
  "title": "Complete project",
  "description": "Finish the API documentation"
}
```

## Example Response

```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the API documentation",
  "completed": false
}
```

## Error Handling

The API handles common request errors:

- `404 Not Found`: Returned when the requested task does not exist.
- `422 Unprocessable Content`: Returned when request data or parameters fail validation.

## Testing

The API endpoints were manually tested using Swagger UI, including:

- CRUD operations.
- Creating tasks with optional fields omitted.
- Invalid request data.
- Requests for non-existent task IDs.
- Successful task creation, retrieval, update, and deletion.

## Author

**Nour El Houda Kareem**

[GitHub Profile](https://github.com/Nour-Elhouda-Kareem)