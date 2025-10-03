from django.core.management.base import BaseCommand
from users.models import User

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Create a superuser
        if not User.objects.filter(email='admin@example.com').exists():
            User.objects.create_superuser('admin@example.com', 'password')
            self.stdout.write(self.style.SUCCESS('Successfully created superuser'))

        # Create a regular user
        if not User.objects.filter(email='user@example.com').exists():
            User.objects.create_user('user@example.com', 'password')
            self.stdout.write(self.style.SUCCESS('Successfully created regular user'))

        self.stdout.write(self.style.SUCCESS('Database seeding complete.'))
