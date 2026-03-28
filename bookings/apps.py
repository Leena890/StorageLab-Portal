"""Configuration for the bookings application."""
from django.apps import AppConfig

class BookingsConfig(AppConfig):
    """Class representing the configuration for the bookings app."""
    name = 'bookings'

    def ready(self):
        """Perform initialization tasks when the app is ready."""
        # pylint: disable=import-outside-toplevel
        from django.contrib import admin
        admin.site.site_header = "Enterprise Storage Lab Portal"
        admin.site.site_title = "Lab Admin Console"
        admin.site.index_title = "Storage Infrastructure Management Dashboard"

