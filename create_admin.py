import os
import django
from dotenv import load_dotenv

# 1. Load the environment variables from your .env file
load_dotenv()

# Linking to your specific project settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Storagelab_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# 2. Fetch the credentials securely from your .env file
# This replaces the hardcoded 'admin_lee', 'lee@example.com', and 'NCI_Project_2026!'
username = os.getenv('ADMIN_USERNAME', 'admin_lee') # 'admin_lee' is a safe fallback
email = os.getenv('ADMIN_EMAIL', 'admin@gmail.com')
password = os.getenv('ADMIN_PASSWORD')

# 3. Security Check: Ensure a password was actually provided in the .env
if not password:
    print("Error: ADMIN_PASSWORD not found in .env file. Superuser creation aborted.")
else:
    # Check if user exists before creating to avoid crashes
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username, email, password)
        print(f"Superuser {username} ({email}) created successfully!")
    else:
        print(f"Superuser {username} already exists.")
