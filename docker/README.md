# docker

Two small Flask services, each with its own Dockerfile on `python:3.13-alpine`.

| Folder | What it does | Port |
|---|---|---|
| `hello-flask` | returns `Hello World!` on `/` | 5000 |
| `names-api` | creates a SQLite table of sample users on start and returns their names on `/get_users` | 3000 |

```bash
cd hello-flask
docker build -t hello-flask .
docker run -d -p 5000:5000 hello-flask

cd ../names-api
docker build -t names-api:0.0.1 .
docker run -d -p 3000:3000 names-api:0.0.1
curl http://localhost:3000/get_users
```

Useful while they run: `docker ps -a`, `docker logs <container>`, `docker stop <container>`.

The full CRUD API with a Dockerfile is in [`../users-api`](../users-api).
