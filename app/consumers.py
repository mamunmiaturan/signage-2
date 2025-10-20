import json
from channels.generic.websocket import AsyncWebsocketConsumer

class TVConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = "tv"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        await self.send(json.dumps({"type":"welcome"}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        # optional heartbeat or timestamp from TV
        pass

    async def tv_control(self, event):
        payload = event['payload']
        await self.send(text_data=json.dumps(payload))
