# Task API

A simple CRUD API built with Python and FastAPI as part of the FlyRank Backend Track – Week 2 Assignment A1.

## Features

- Create tasks
- Retrieve all tasks
- Retrieve an individual task
- Update task titles and completion status
- Delete tasks
- Input validation and error handling
- Interactive API documentation using Swagger UI

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Git and GitHub

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Zen060809/flyrank-task-api.git
cd flyrank-task-api
```

### 2. Install dependencies

```bash
pip install fastapi uvicorn
```

### 3. Start the server

```bash
uvicorn main:app --reload
```

The API will run at `http://localhost:8000`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Get API information |
| GET | `/health` | Check API health |
| GET | `/tasks` | Retrieve all tasks |
| POST | `/tasks` | Create a task |
| GET | `/tasks/{task_id}` | Retrieve one task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example Requests

### Create a task

```bash
curl -X POST "http://localhost:8000/tasks" \
-H "Content-Type: application/json" \
-d '{"title":"Learn FastAPI"}'
```

### Retrieve all tasks

```bash
curl http://localhost:8000/tasks
```

### Update a task

```bash
curl -X PUT "http://localhost:8000/tasks/1" \
-H "Content-Type: application/json" \
-d '{"title":"Master FastAPI","done":true}'
```

### Delete a task

```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

## Sample curl Output

Command:

```bash
curl -i http://localhost:8000/health
```

Response:

```text
HTTP/1.1 200 OK
date: Wed, 30 Dec 2026 08:09:15 GMT
server: uvicorn
content-length: 15
content-type: application/json

{"status":"ok"}
```

## Error Handling

- `400 Bad Request` – Invalid request body or missing/empty title.
- `404 Not Found` – Task does not exist.
- `201 Created` – Task successfully created.
- `204 No Content` – Task successfully deleted.

## Swagger Documentation

FastAPI provides interactive API documentation through Swagger UI.

Visit: `http://localhost:8000/docs`

![Swagger UI](swagger-screenshot.png)

## Data Storage

Tasks are stored in an in-memory Python list. Task data resets whenever the server restarts. No external database is used.

## Project Structure

```text
flyrank-task-api/
├── main.py
├── swagger-screenshot.png
├── README.md
└── .gitignore
```

## Author

Muhammad Zain Haider

FlyRank Backend Track – Week 2 Assignment A1