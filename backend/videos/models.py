from django.db import models
from django.contrib.auth import get_user_model

from . constants import VIDEO_NAME

User = get_user_model()


class Video(models.Model):
    owner = models.ForeignKey(User, verbose_name='Владелец',
                              on_delete=models.CASCADE, related_name='videos')
    is_published = models.BooleanField('Опубликовано', default=False)
    name = models.CharField('Название', max_length=VIDEO_NAME)
    total_likes = models.PositiveIntegerField('лайки', default=0)
    created_at = models.DateTimeField('Время создания', auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Видео'
        verbose_name_plural = 'Видео'


class VideoFile(models.Model):

    class VideoQualuty(models.TextChoices):
        HD = 'HD, 720p'
        FHD = 'FHD, 1080p'
        UHD = 'UHD, 4k'

    video = models.ForeignKey(Video, verbose_name='Видео',
                              on_delete=models.CASCADE,
                              related_name='files')
    file = models.FileField('Название файла', upload_to='videos/',
                            blank=True, null=True)
    quality = models.CharField('Качество', choices=VideoQualuty.choices)

    def __str__(self):
        return self.video.name

    class Meta:
        verbose_name = 'Файл'
        verbose_name_plural = 'Файлы'
        unique_together = ('video', 'quality')


class Like(models.Model):
    video = models.ForeignKey(Video, verbose_name='Лайк на видео',
                              on_delete=models.CASCADE, related_name='likes',)
    user = models.ForeignKey(User, verbose_name='Лайк от пользователя',
                             on_delete=models.CASCADE,
                             related_name='likes')

    def __str__(self):
        return self.video.name

    class Meta:
        verbose_name = 'Лайк'
        verbose_name_plural = 'Лайки'
        unique_together = ('video', 'user')
