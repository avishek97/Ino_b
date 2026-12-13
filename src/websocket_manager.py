from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connection: dict[int, WebSocket] = {}
    async def connect(self, websocket: WebSocket, user_id):
        await websocket.accept()
        self.active_connection[user_id] = websocket
        print(f"User {user_id} Connected, Socket Established!")
    def disconnect(self, user_id):
        self.active_connection.pop(user_id)
        print(f"User {user_id} disconnected")
    async def send(self, user_id, message: dict):
        websocket = self.active_connection.get(user_id)
        if websocket:
            await websocket.send_json(message)
manager = ConnectionManager()
    