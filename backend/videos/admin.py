from django.contrib import admin

from .models import Video, VideoFile, Like


class VideoAdminInlines(admin.TabularInline):
    model = VideoFile
    min_num = 1


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner__username', 'is_published', 'name',
                    'total_likes', 'created_at')
    lsit_editable = ('owner_username', 'is_published', 'name',
                     'total_likes', 'created_at')
    search_fields = ('owner__username', 'is_published', 'name',
                     'total_likes', 'created_at')
    ordering = ('owner__username',)
    list_filter = ('owner__username',)
    inlines = (VideoAdminInlines,)


@admin.register(VideoFile)
class VideoFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'file', 'quality')
    list_editable = ('file', 'quality')
    search_fields = ('file', 'quality')
    list_filter = ('file',)
    ordering = ('file',)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'video', 'user')
    list_editable = ('video', 'user')
    search_fields = ('video', 'user')
    ordering = ('video',)
