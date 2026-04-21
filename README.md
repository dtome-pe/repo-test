# Taskflow

A lightweight REST API for managing tasks and projects.

## Requirements

- Python 3.9+
- PostgreSQL 13+
- Redis (optional, for caching)

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database credentials
python src/app.py
```

## Configuration

See `.env.example` for available environment variables. The most important ones:

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection string |
| `SECRET_KEY` | JWT signing secret |
| `DEBUG` | Enable debug mode |

## API Overview

Base URL: `http://localhost:5000/api/v1`

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a task |
| GET | `/tasks/:id` | Get a task |
| PUT | `/tasks/:id` | Update a task |
| DELETE | `/tasks/:id` | Delete a task |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/users/register` | Register a new user |
| POST | `/users/login` | Login |

## Authentication

Most endpoints require a Bearer token in the `Authorization` header. Obtain one by logging in.

<!-- TODO: document token refresh flow -->

## Running Tests

```bash
pytest tests/
```

Note: integration tests require a running database. Set `TEST_DATABASE_URL` in your environment.

## Known Issues

- Pagination is not yet implemented on list endpoints
- File attachments on tasks are planned but not built
- Rate limiting is disabled in this version
