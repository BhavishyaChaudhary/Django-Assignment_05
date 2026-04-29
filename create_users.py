from django.contrib.auth.models import User

# Create a test user if it doesn't exist
if not User.objects.filter(username='student1').exists():
    User.objects.create_user(username='student1', password='pass123', first_name='John', last_name='Doe')
    print("Created user: student1")
else:
    print("User student1 already exists")

# Create another test user
if not User.objects.filter(username='student2').exists():
    User.objects.create_user(username='student2', password='pass123', first_name='Jane', last_name='Smith')
    print("Created user: student2")
else:
    print("User student2 already exists")

# Create a superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(username='admin', email='admin@test.com', password='admin123')
    print("Created superuser: admin")
else:
    print("Superuser admin already exists")

print("All users created successfully!")
