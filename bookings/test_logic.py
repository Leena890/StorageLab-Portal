"""
Security and Logic Tests for the StorageLab Booking Portal.
Verifies Role-Based Access Control (RBAC) and Conflict Validation.
"""
import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.utils.crypto import get_random_string
from bookings.models import Service, Appointment

@pytest.mark.django_db
class TestStorageLabSecurity:
    """
    Test suite for verifying the integrity of lab provisioning.
    """

    @pytest.fixture(autouse=True)
    def setup_data(self):
        """
        Sets up a persistent test environment.
        Uses random strings to avoid 'Hardcoded Password' security flags.
        """
        # FIX: Generate a random password instead of using 'password123'
        self.test_password = get_random_string(length=16)

        self.user = User.objects.create_user(
            username="leena_test",
            password=self.test_password
        )
        self.other_user = User.objects.create_user(
            username="attacker",
            password=self.test_password
        )
        self.service = Service.objects.create(
            name="NetApp Lab",
            description="Test Lab",
            price=50.00
        )

    def test_double_booking_prevention(self):
        """Use Case: System must block two users from booking the same slot."""
        Appointment.objects.create(
            user=self.user,
            service=self.service,
            admin_name="Leena",
            admin_email="leena@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        duplicate = Appointment(
            user=self.other_user,
            service=self.service,
            admin_name="Attacker",
            admin_email="attack@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        with pytest.raises(ValidationError):
            duplicate.full_clean()

    def test_unauthorized_deletion(self, client):
        """Use Case: A user should NOT be able to delete another user's lab."""
        lab = Appointment.objects.create(
            user=self.user,
            service=self.service,
            admin_name="Leena",
            admin_email="leena@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        # FIX: Use the random password for login
        client.login(username="attacker", password=self.test_password)

        url = reverse('delete_booking', args=[lab.id])
        response = client.get(url)

        assert Appointment.objects.filter(id=lab.id).exists()
        assert response.status_code == 302
