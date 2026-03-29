import os
import django

# This line tells the script which settings file to use for your project
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Storagelab_portal.settings')

# This starts up the Django environment so we can talk to the database
django.setup()

from django.contrib.auth import get_user_model

# We use get_user_model to make sure we are using the correct User table
User = get_user_model()

# These are your new credentials for the live site
username = 'admin_lee'
email = 'lee@example.com'
password = 'NCI_Project_2026!'

# This check prevents the script from crashing if the user already exists
if not User.objects.filter(username=username).exists():
    # This specifically creates a user with "is_superuser" and "is_staff" set to True
    User.objects.create_superuser(username, email, password)
    print(f"Superuser {username} created successfully!")
else:
    print(f"Superuser {username} already exists.")