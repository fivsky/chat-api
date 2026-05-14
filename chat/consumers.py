import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import Room, Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'

        # Добавляем текущее соединение в группу комнаты
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()   # Принять соединение

    async def disconnect(self, close_code):
        # Убираем из группы
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        # Получили сообщение от клиента
        data = json.loads(text_data)
        user = data['user']
        content = data['content']

        # Сохраняем в БД (Room создаётся при первом сообщении)
        room, _ = Room.objects.get_or_create(name=self.room_name)
        Message.objects.create(room=room, user=user, content=content)

        # Отправляем всем в группе (включая отправителя) событие "chat_message"
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',   # название метода для обработки
                'user': user,
                'content': content,
            }
        )

    async def chat_message(self, event):
        # Метод, вызываемый при получении события 'chat_message'
        await self.send(text_data=json.dumps({
            'user': event['user'],
            'content': event['content'],
        }))