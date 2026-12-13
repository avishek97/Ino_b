from fastapi import WebSocket, APIRouter, WebSocketDisconnect
from src.websocket_manager import manager

socketConnection = APIRouter()
connection = {}

@socketConnection.websocket('/ws/{user_id}')
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(websocket, user_id)

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(user_id)