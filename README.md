# NexusChat API

A production-style **real-time chat API** built with **FastAPI**, **PostgreSQL**, and **WebSockets** — featuring JWT authentication, room-based messaging, live presence tracking, typing indicators, and read receipts.

## Features

- **Authentication** — JWT-based signup/login, secure password hashing
- **Users** — Profile management, online/offline presence with last-seen timestamps
- **Rooms** — Create rooms, manage membership, join/leave functionality
- **Messages** — Send messages, paginated message history per room
- **Real-time (WebSockets)**
  - Live message broadcasting to all room members
  - Online/offline presence updates
  - Typing indicators
  - Read receipts

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Real-time:** Native WebSockets
- **Validation:** Pydantic
- **Auth:** JWT (JSON Web Tokens)

## Project Architecture

The project follows a layered, production-style architecture:

app/
├── main.py # Application entry point
├── core/ # Config, security, logging
├── database/ # DB connection/session setup
├── models/ # SQLAlchemy ORM models
├── schemas/ # Pydantic request/response schemas
├── repositories/ # Data access layer
├── services/ # Business logic layer
├── routers/ # API route handlers (HTTP + WS)
├── dependencies/ # Auth & permission dependencies
└── websockets/ # Connection manager & event schemas


## Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL

### Installation

1. Clone the repository
```bash
   git clone https://github.com/<your-username>/nexuschat-api-project.git
   cd nexuschat-api-project
```

2. Create and activate a virtual environment
```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
```

3. Install dependencies
```bash
   pip install -r requirements.txt
```

4. Set up environment variables (create a `.env` file)

DATABASE_URL=postgresql://user:password@localhost:5432/nexuschat
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60


5. Run the application
```bash
   uvicorn app.main:app --reload
```

6. Open the interactive API docs at `http://127.0.0.1:8000/docs`

## API Overview

| Endpoint | Method | Description |
|---|---|---|
| `/auth/login` | POST | Authenticate and receive JWT |
| `/users/me` | GET | Get current user's profile |
| `/users/{user_id}` | GET | Get a user's profile |
| `/users/{user_id}/presence` | GET | Get a user's online/offline status |
| `/rooms/{room_id}/messages` | POST | Send a message in a room |
| `/rooms/{room_id}/messages` | GET | Get paginated message history |
| `/ws/{room_id}?token=<jwt>` | WebSocket | Real-time connection for live events |

### WebSocket Events

**Server → Client:** `new_message`, `user_joined`, `user_left`, `presence_update`, `typing`, `read_receipt`

**Client → Server:**
```json
{"type": "typing", "is_typing": true}
{"type": "read", "message_id": 5}
```

## License

This project is open source and available under the MIT License.