from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import TVGroupState

def send_group_command(group_name, action, time=None):
    """
    Send WebSocket command to a group of TVs.
    """
    payload = {"action": action}
    if time is not None:
        payload["time"] = time

    # Send WebSocket
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "tv",  # can implement group-specific channel later
        {"type": "tv_control", "payload": payload}
    )

    # Update DB
    state, created = TVGroupState.objects.get_or_create(group_name=group_name)
    state.status = action
    if action == "play":
        state.current_time = time if time is not None else state.current_time
    state.save()

    return state
