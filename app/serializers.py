from rest_framework import serializers
from .models import Device, Video, PlaylistItem, DevicePlaylist

class VideoSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Video
        fields = ["id", "title", "duration", "file_url"]

    def get_file_url(self, obj):
        request = self.context.get("request")
        if request:
            return request.build_absolute_uri(obj.file.url)
        return obj.file.url

class PlaylistItemSerializer(serializers.ModelSerializer):
    video = VideoSerializer()

    class Meta:
        model = PlaylistItem
        fields = ["order", "video"]

class DevicePlaylistSerializer(serializers.ModelSerializer):
    playlist = serializers.SerializerMethodField()
    device_name = serializers.CharField(source='device.name', read_only=True)

    class Meta:
        model = DevicePlaylist
        fields = ["device_name", "playlist"]

    def get_playlist(self, obj):
        items = obj.items.all().order_by("order")
        return PlaylistItemSerializer(items, many=True, context=self.context).data
