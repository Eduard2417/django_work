from rest_framework import serializers
from django.contrib.auth import get_user_model

from videos.models import Video, VideoFile

User = get_user_model()


class VideoFilesSerializer(serializers.ModelSerializer):

    class Meta:
        model = VideoFile
        fields = ('file', 'quality')


class VideoSerializer(serializers.ModelSerializer):

    owner = serializers.StringRelatedField()
    files = VideoFilesSerializer(many=True)

    class Meta:
        model = Video
        fields = ('pk', 'owner', 'name', 'total_likes',
                  'created_at', 'files')
