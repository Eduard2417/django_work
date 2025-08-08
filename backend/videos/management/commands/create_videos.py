from random import randint, choice

from django.core.management import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from videos.models import Video, VideoFile

User = get_user_model()


class Command(BaseCommand):
    help = """
        Создает определенное количество видео и файлов в
        соответствии с параметрами:
        - value: количество видео для создания
        - (Video) owner: случайный владелец
        - name: имя видео будет name + значение
        - is_published: случайное значение для статуса опубликованности
        - (VideoFile) video: выбор видео по номеру из созданных видео
        - quality: случайный выбор качества видео

        Пример использования:
        py manage.py create_videos.py -value=10
        """

    def handle(self, *args, **options):
        value = options['value']
        videos = []

        all_users = list(User.objects.all())
        if not all_users:
            raise CommandError("Пользователей не существует!")

        videos = [
            Video(
                owner=choice(all_users),
                name=f'video_{i}',
                is_published=randint(0, 1))
            for i in range(value)
        ]
        Video.objects.bulk_create(videos)

        choices = [quality.value for quality in VideoFile.VideoQualuty]

        files = [VideoFile(video=videos[i],
                           quality=choice(choices)) for i in range(value)]

        VideoFile.objects.bulk_create(files)

    def add_arguments(self, parser):
        parser.add_argument('-value', type=int,
                            help='Колличество видео', required=True)
