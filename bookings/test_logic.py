"""
Security and Logic Tests for the StorageLab Booking Portal.
Verifies Role-Based Access Control (RBAC) and Conflict Validation.
"""

# pylint: disable=attribute-defined-outside-init
# pylint: disable=no-member

from django.core.exceptions import ValidationError
from django.urls import reverse
from django.contrib.auth.models import User
import pytest
from bookings.models import Service, Appointment

@pytest.mark.django_db
class TestStorageLabSecurity:
    """
    Test suite for verifying the integrity of lab provisioning.
    Checks for double-booking prevention and unauthorized access.
    """

    @pytest.fixture(autouse=True)
    def setup_data(self):
        """
        Sets up a persistent test environment with a service and two users.
        Uses # nosec to skip Bandit hardcoded password checks for testing.
        """
        self.test_pass = "TemporaryTestPass123!"  # nosec

        self.user = User.objects.create_user(
            username="leena_test",
            password=self.test_pass
        )
        self.other_user = User.objects.create_user(
            username="attacker",
            password=self.test_pass
        )
        self.service = Service.objects.create(
            name="NetApp Lab",
            description="Test Lab",
            price=50.00
        )

    def test_double_booking_prevention(self):
        """Use Case: System must block two users from booking the same slot."""
        # Book the first slot
        Appointment.objects.create(
            user=self.user,
            service=self.service,
            admin_name="Leena",
            admin_email="leena@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        # Try to book the EXACT same slot again
        duplicate = Appointment(
            user=self.other_user,
            service=self.service,
            admin_name="Attacker",
            admin_email="attack@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        # Verify that the model raises a ValidationError
        with pytest.raises(ValidationError):
            duplicate.full_clean()

    def test_unauthorized_deletion(self, client):
        """Use Case: A user should NOT be able to delete another user's lab."""
        # Create a lab owned by Leena
        lab = Appointment.objects.create(
            user=self.user,
            service=self.service,
            admin_name="Leena",
            admin_email="leena@test.com",
            date="2026-04-01",
            time="10:00:00"
        )

        # FIX: Changed 'test_password' to 'self.test_pass' to match setup_data
        client.login(username="attacker", password=self.test_pass) # nosec

        # Try to hit the delete URL for Leena's lab
        url = reverse('delete_booking', args=[lab.id])
        response = client.get(url)

        # Verify the lab still exists (It wasn't deleted)
        assert Appointment.objects.filter(id=lab.id).exists() #nosec

        # Verify the user is redirected back with an error (302)
        assert response.status_code == 302 #nosec
