from django.db.models import Q, F, Sum, OuterRef, Value
from django.db import transaction
from django.contrib.auth import get_user_model
from django.db.models.functions import Coalesce
from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import permissions
from rest_framework import status

from videos.models import Video, Like
from .serializers import VideoSerializer


class VideoViewSet(mixins.RetrieveModelMixin,
                   mixins.ListModelMixin, GenericViewSet):

    serializer_class = VideoSerializer

    def get_queryset(self):
        if self.request.user.is_staff or self.request.user.is_superuser:
            return Video.objects.all()
        if self.request.user.is_authenticated:
            return Video.objects.filter(Q(is_published=True)
                                        | Q(owner=self.request.user))
        return Video.objects.filter(is_published=True)

    @staticmethod
    def get_like_with_lock(video, user):
        return Like.objects.select_for_update(
            ).filter(video=video, user=user).first()

    @action(methods=['POST', 'DELETE'], detail=True,
            permission_classes=[permissions.IsAuthenticated])
    def likes(self, request, *args, **kwargs):
        video = self.get_object()
        user = self.request.user

        if request.method == 'POST':
            with transaction.atomic():
                like = self.get_like_with_lock(video, user)

                if not like:
                    like = Like.objects.create(video=video, user=user)
                    video.total_likes += 1
                    video.save()
                    return Response({'message': 'Поставлен лайк'},
                                    status=status.HTTP_201_CREATED)
                return Response({'message': 'Лайк уже существует'},
                                status=status.HTTP_200_OK)

        if request.method == 'DELETE':
            with transaction.atomic():
                like = self.get_like_with_lock(video, user)

                if like:
                    video.total_likes -= 1
                    video.save()
                    like.delete()
                    return Response({'message': 'Лайк удален'},
                                    status=status.HTTP_204_NO_CONTENT)
                return Response({'message': 'Лайк не найден'},
                                status=status.HTTP_404_NOT_FOUND)

    @action(methods=['GET'], detail=False,
            permission_classes=[permissions.IsAdminUser])
    def ids(self, request, *args, **kwargs):
        return Response({'ids': Video.objects.values_list('id', flat=True)},
                        status=status.HTTP_200_OK)

    @action(methods=['GET'], detail=False,
            permission_classes=[permissions.IsAdminUser],
            url_path='statistics-subquery')
    def statistics_subquery(self, request, *args, **kwargs):
        User = get_user_model()
        users_likes = (
            Video.objects.filter(is_published=True,
                                 owner=OuterRef('pk'))
                         .values('owner')
                         .annotate(likes_sum=Sum('total_likes'))
                         .values('likes_sum')
        )
        users_likes = User.objects.values('username').annotate(
            likes_sum=Coalesce(users_likes, Value(0)))
        return Response({'users_likes': users_likes},
                        status=status.HTTP_200_OK)

    @action(methods=['GET'], detail=False,
            permission_classes=[permissions.IsAdminUser],
            url_path='statistics-group-by')
    def statistics_group_by(self, request, *args, **kwargs):
        users_likes = (
            Video.objects.filter(is_published=True)
            .values('owner')
            .annotate(username=F('owner__username'),
                      likes_sum=Sum('total_likes'))
            .values('username', 'likes_sum'))
        return Response({'users_likes': users_likes},
                        status=status.HTTP_200_OK)
