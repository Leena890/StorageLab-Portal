from django.apps import AppConfig

class BookingsConfig(AppConfig):
    name = 'bookings'

    def ready(self):
        from django.contrib import admin
        admin.site.site_header = "Enterprise Storage Lab Portal"
        admin.site.site_title = "Lab Admin Console"
        admin.site.index_title = "Storage Infrastructure Management Dashboard"