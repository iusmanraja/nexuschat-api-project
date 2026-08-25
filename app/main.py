from fastapi import FastAPI
from app.core.config import settings
from app.core.logging import setup_logging
from app.routers import auth, users, rooms, messages, ws


setup_logging()


app = FastAPI(
    title="NexusChat API",
    description="A production-style real-time chat API built with FastAPI,"
                "PostgreSQL, and WebSockets.",
    version="1.0.0",
)



app.include_router(auth.router)
app.include_router(users.router)
app.include_router(rooms.router)
app.include_router(messages.router)
app.include_router(ws.router)



@app.get("/", tags=["Health"])
def root():
    return {"message": "NexusChat API is running", "status": "ok"}