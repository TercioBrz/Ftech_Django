import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatMainConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "chat"
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()
        print(f"[CONNECT] Novo cliente conectado: {self.channel_name}")

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)
        print(f"[DISCONNECT] Cliente saiu: {self.room_group_name}")

    async def receive(self, text_data=None, bytes_data=None):
        if not text_data:
            return
        data = json.loads(text_data)
        username = data.get("username", "Anônimo")
        message = data.get("message", "").strip()
        print(f"[RECEIVE] {username}: {message}")

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "username": username,
                "message": message
            }
        )

    async def chat_message(self, event):
        print(f"[BROADCAST] Enviando: {event}")
        await self.send(text_data=json.dumps({
            "username": event["username"],
            "message": event["message"]
        }))
