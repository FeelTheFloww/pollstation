# PollStation

**English** | [Français](README.fr.md)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white) ![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A polls & votes REST API built with **FastAPI**, **SQLAlchemy** and **Pydantic**, following a layered architecture (controllers → services → DAO → models).

## Quick start

```bash
pip install -r requirements.txt
uvicorn main:app
```

The API runs at http://localhost:8000 — interactive Swagger docs at http://localhost:8000/docs.

## Architecture

| Layer | Role |
|---|---|
| `controllers/` | FastAPI routes |
| `services/` | Business logic (validation rules, vote uniqueness, poll lifecycle) |
| `dao/` | Database access (CRUD) |
| `models/` | SQLAlchemy tables (Poll, Option, Vote) |
| `schemas/` | Pydantic request/response models |

## API overview

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/polls` | Create a poll (≥ 2 options, optional future `closes_at`) |
| `GET` | `/polls` | List polls (`?status=open\|closed`) |
| `GET` | `/polls/{id}` | Poll detail with its options |
| `POST` | `/polls/{id}/vote` | Vote (anonymous `voter_token`, one vote per poll) |
| `GET` | `/polls/{id}/results` | Results with vote counts and percentages |
| `DELETE` | `/polls/{id}` | Delete a poll (refused if it has votes) |
| `GET` | `/stats` | Global stats (polls, votes, top poll) |

Business rules return proper HTTP codes: `400` (rule violation), `404` (not found), `409` (conflict: closed poll, duplicate vote, delete with votes), `422` (invalid body).

Full request/response examples are documented in the [French README](README.fr.md) and in the Swagger UI.

---

## 🗺️ Roadmap

- [ ] Unit and integration tests (pytest + httpx)
- [ ] JWT authentication for poll administration
- [ ] Dockerfile + docker-compose
- [ ] Pagination and rate limiting
- [ ] Simple web frontend

## License

[MIT](LICENSE)
