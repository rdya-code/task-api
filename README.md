# Task API

A small in-memory CRUD API for managing a to-do list, built with FastAPI as part of the W2 · A1 assignment.

## What this is

Task API lets a client create, read, update, and delete tasks. Data is stored in memory only — it resets to 3 seed tasks whenever the server restarts (no database yet).

## How to run it

Open a terminal, `cd` into this project folder (where `main.py` lives), then run:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open:
- http://localhost:8000/ — API info
- http://localhost:8000/docs — Swagger UI (interactive docs)

## Endpoints

| Method | Path | Description | Success | Error |
|---|---|---|---|---|
| GET | `/` | API info | 200 | — |
| GET | `/health` | Health check | 200 | — |
| GET | `/tasks` | List all tasks (supports `?done=` and `?search=`) | 200 | — |
| GET | `/tasks/{id}` | Get one task | 200 | 404 if not found |
| POST | `/tasks` | Create a task (`{"title": "..."}`) | 201 | 400 if title missing/empty |
| PUT | `/tasks/{id}` | Update a task's title/done | 200 | 400 invalid body, 404 not found |
| DELETE | `/tasks/{id}` | Delete a task | 204 | 404 if not found |
| GET | `/stats` | Task counts (bonus) | 200 | — |
| POST | `/reset` | Reset to seed data (bonus) | 200 | — |

## Example: `curl -i` output

```
$ curl -s -i http://localhost:8000/tasks
HTTP/1.1 200 OK
content-type: application/json

[{"id":1,"title":"Buy milk","done":false},{"id":2,"title":"Write README","done":false},{"id":3,"title":"Push to GitHub","done":true}]
```

## Swagger screenshot

<img width="950" height="432" alt="Screenshot 2026-07-14 144009" src="https://github.com/user-attachments/assets/7f01bb4a-3614-4eb0-9325-887ce4d4933d" />
<img width="895" height="434" alt="Screenshot 2026-07-14 143005" src="https://github.com/user-attachments/assets/2a89fb5b-0e26-4480-80bc-9c097c694003" />
<img width="944" height="441" alt="Screenshot 2026-07-14 142904" src="https://github.com/user-attachments/assets/d99be9eb-f3bf-4e46-b4f2-d28023093c82" />
<img width="902" height="283" alt="Screenshot 2026-07-14 144304" src="https://github.com/user-attachments/assets/b47ba76a-e094-426e-a092-148f7c98a5c5" />


## The mortality experiment

After restarting the server, GET /tasks returned only the 3 seed tasks — the task I created earlier was gone. This is because data is stored in memory (a Python list), which resets whenever the program restarts; nothing was saved to disk.

