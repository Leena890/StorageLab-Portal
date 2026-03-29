import os
import django

# Linking to your specific project settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Storagelab_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = 'admin_lee'
email = 'lee@example.com'
password = 'NCI_Project_2026!'

# Check if user exists before creating to avoid crashes
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print(f"Superuser {username} created successfully!")
else:
    print(f"Superuser {username} already exists.")
