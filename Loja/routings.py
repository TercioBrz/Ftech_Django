from django.urls import re_path
from vendas.consumer import ChatMainConsumer

websocket_urlpatterns = [
    re_path(r"^ws/chat/?$", ChatMainConsumer.as_asgi()),
]
