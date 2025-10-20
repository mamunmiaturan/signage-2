from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json
from .models import Device, DevicePlaylist

@api_view(['GET'])
def device_playlist(request, device_uuid):
    try:
        device = Device.objects.get(uuid=device_uuid)
    except Device.DoesNotExist:
        return Response({"error": "Device not found"}, status=404)

    playlist = DevicePlaylist.objects.filter(device=device).first()
    if not playlist:
        return Response({"device_name": device.name, "playlist": []})

    from .serializers import DevicePlaylistSerializer
    serializer = DevicePlaylistSerializer(playlist, context={"request": request})
    return Response(serializer.data)

def tv_player_view(request):
    return render(request, 'tv_player.html')

@csrf_exempt
def control_all(request):
    """
    Broadcast commands to all TVs via WebSocket
    POST payload example: {"action":"pause"} or {"action":"play"} or {"action":"skip"}
    """
    if request.method != "POST":
        return JsonResponse({"error":"POST required"}, status=400)

    try:
        payload = json.loads(request.body)
    except:
        return JsonResponse({"error":"invalid JSON"}, status=400)

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "tv",
        {
            "type": "tv_control",
            "payload": payload
        }
    )

    return JsonResponse({"status":"ok", "broadcast":payload})
