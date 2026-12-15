# User Service

**Python · Uvicorn · JWT · MinIO**

Handles registration, login and user profiles for the chat client. JWT handling and file storage live alongside the account services.

## Getting started

```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8001
```

Use a virtual environment. Before starting Uvicorn, review [configuration](app/config.py) and provide database, storage and authentication settings. The [Docker image](Dockerfile) listens on port `8000` internally.

## Code guide

[Authentication](app/api/auth.py) · [Users](app/api/user.py) · [Entry point](app/main.py) · [Web client](https://github.com/sh4d0wwq/frontend)

---

User Service microservice, part of course work for discipline "Computer Systems and Networks" · Yahor Lashchenka
