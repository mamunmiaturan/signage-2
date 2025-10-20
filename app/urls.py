from django.urls import path
from .views import device_playlist, tv_player_view, control_all

urlpatterns = [
    path('api/<str:device_uuid>/', device_playlist, name='device-playlist'),
    path('tv_player/', tv_player_view, name='tv-player'),
    path('control/', control_all, name='control-all'),
]
