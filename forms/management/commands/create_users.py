from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Create test users for the exam portal'

    def handle(self, *args, **options):
        # Create test user 1
        if not User.objects.filter(username='student1').exists():
            User.objects.create_user(
                username='student1',
                password='pass123',
                first_name='John',
                last_name='Doe',
                email='john@test.com'
            )
            self.stdout.write(self.style.SUCCESS('Created user: student1 (password: pass123)'))
        else:
            self.stdout.write('User student1 already exists')

        # Create test user 2
        if not User.objects.filter(username='student2').exists():
            User.objects.create_user(
                username='student2',
                password='pass123',
                first_name='Jane',
                last_name='Smith',
                email='jane@test.com'
            )
            self.stdout.write(self.style.SUCCESS('Created user: student2 (password: pass123)'))
        else:
            self.stdout.write('User student2 already exists')

        # Create superuser/admin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@test.com',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('Created superuser: admin (password: admin123)'))
        else:
            self.stdout.write('Superuser admin already exists')

        self.stdout.write(self.style.SUCCESS('\nAll users are ready!'))
        self.stdout.write('\nTest Credentials:')
        self.stdout.write('  Student 1: student1 / pass123')
        self.stdout.write('  Student 2: student2 / pass123')
        self.stdout.write('  Admin: admin / admin123')
