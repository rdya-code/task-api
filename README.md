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

_(paste your screenshot of `/docs` here after you run `Try it out` through the full CRUD cycle)_

## The mortality experiment

_(after you restart the server and hit `GET /tasks`, write 2 sentences here about what happened and why — this is what Week 3's database lesson is for)_

## AI vs me (Stage 7, optional)

_(if you do the bonus stage: paste your own prompt, then list at least 3 concrete differences between your hand-built code and the AI's)_
