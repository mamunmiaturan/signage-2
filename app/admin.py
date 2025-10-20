from django.contrib import admin
from .models import Device, Video, PlaylistItem, DevicePlaylist, TVGroupState

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration', 'created_at']
    search_fields = ['title']

class PlaylistItemInline(admin.TabularInline):
    model = PlaylistItem
    extra = 1

@admin.register(DevicePlaylist)
class DevicePlaylistAdmin(admin.ModelAdmin):
    list_display = ['device', 'updated_at']
    inlines = [PlaylistItemInline]

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ['uuid', 'name', 'model', 'location', 'status', 'last_seen']
    search_fields = ['uuid', 'name', 'location']
    list_filter = ['status', 'model']

@admin.register(TVGroupState)
class TVGroupStateAdmin(admin.ModelAdmin):
    list_display = ['group_name', 'current_video_index', 'status', 'current_time', 'updated_at']
    list_filter = ['status', 'group_name']
