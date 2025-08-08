from django.core.management import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = """
        Создает определенное количество пользователей в
        соответствии с параметрами:
        - value: количество пользователей для создания
        - username: имя пользователя в формате username+номер
        - password: пароль пользователя в формате password+номер

        Пример использования:
        py manage.py create_users.py -value=10
        """

    def handle(self, *args, **options):
        value = options['value']
        users = [User(username='username'+str(i), password='password'+str(i))
                 for i in range(value)]
        User.objects.bulk_create(users)

    def add_arguments(self, parser):
        parser.add_argument('-value', type=int,
                            help='Колличество пользователей', required=True)
