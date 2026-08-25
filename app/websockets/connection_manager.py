from typing import Dict, Set
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        # room_id -> set of active WebSocket connections in that room
        self.active_connections: Dict[int, Set[WebSocket]] = {}

    async def connect(self, room_id: int, websocket: WebSocket):
        await websocket.accept()
        if room_id not in self.active_connections:
            self.active_connections[room_id] = set()
        self.active_connections[room_id].add(websocket)

    def disconnect(self, room_id: int, websocket: WebSocket):
        if room_id in self.active_connections:
            self.active_connections[room_id].discard(websocket)
            # Agar room mein koi connection nahi bacha, to entry hi hata dein
            if not self.active_connections[room_id]:
                del self.active_connections[room_id]

    async def broadcast_to_room(self, room_id: int, message: dict, exclude: WebSocket | None = None):
        connections = self.active_connections.get(room_id, set())
        dead_connections = []

        for connection in connections:
            if connection is exclude:
                continue
            try:
                await connection.send_json(message)
            except Exception:
                dead_connections.append(connection)

        for dead in dead_connections:
            self.disconnect(room_id, dead)

    def get_room_connection_count(self, room_id: int) -> int:
        return len(self.active_connections.get(room_id, set()))


manager = ConnectionManager()