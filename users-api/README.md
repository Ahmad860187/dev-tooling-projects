# users-api

A REST API for a users table, built with Flask and SQLite. On first run it creates `database.db` and adds five sample users (all made up).

| Method | Route | What it does |
|---|---|---|
| GET | `/api/users` | list all users |
| GET | `/api/users/<user_id>` | one user, or `{}` if the id doesn't exist |
| POST | `/api/users/add` | add a user from a JSON body |
| PUT | `/api/users/update` | update a user (the body includes `user_id`) |
| DELETE | `/api/users/delete/<user_id>` | delete a user |

## Run it

```bash
pip install -r requirements.txt
python app.py            # http://127.0.0.1:5000/api/users
```

## Postman

Import both files in `postman/`. The collection has a request for each route with saved example responses, and the environment sets the base URL.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The 11 tests cover every database function and every route. Each test runs in its own temporary folder, so the real `database.db` is never touched.

## Docker

```bash
docker build -t users-api .
docker run -p 5000:5000 users-api
```

The Dockerfile sets `HOST=0.0.0.0` so the API is reachable from outside the container. Run locally, it only listens on 127.0.0.1.
