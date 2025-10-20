from django.db import models
from django.utils import timezone

class Device(models.Model):
    uuid = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=20, default="offline")
    last_seen = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

class Video(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='videos/')
    duration = models.PositiveIntegerField(help_text="Duration in seconds")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class DevicePlaylist(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="playlists")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Playlist {self.device.name}"

class PlaylistItem(models.Model):
    playlist = models.ForeignKey(DevicePlaylist, on_delete=models.CASCADE, related_name="items")
    video = models.ForeignKey(Video, on_delete=models.CASCADE)
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.video.title} ({self.playlist.device.name})"

class TVGroupState(models.Model):
    group_name = models.CharField(max_length=50)
    current_video_index = models.PositiveIntegerField(default=0)
    current_time = models.FloatField(default=0)  # seconds
    status = models.CharField(max_length=20, default="stopped")  # playing/paused/stopped
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.group_name} - {self.status}"
