from django.urls import path, include

from rest_framework import routers

from . import views

router = routers.DefaultRouter()
router.register('videos', views.VideoViewSet, basename='video')

app_name = 'api'

urlpatterns = [
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
    path('', include(router.urls))
]
