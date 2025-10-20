from django.urls import re_path
from .consumers import TVConsumer

websocket_urlpatterns = [
    re_path(r'ws/tv/', TVConsumer.as_asgi()),
]
