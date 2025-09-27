from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create test users for the application"

    def handle(self, *args, **options):
        # Create admin user
        admin_user, created = User.objects.get_or_create(
            email="admin@ostrovok.ru",
            defaults={
                "username": "admin",
                "first_name": "rating:4.8,bookings:25,secret:true",
                "last_name": "Admin User",
            },
        )
        if created:
            admin_user.set_password("admin123")
            admin_user.save()
            self.stdout.write(self.style.SUCCESS("Created admin user"))

        # Create low_admin user
        low_admin_user, created = User.objects.get_or_create(
            email="low_admin@ostrovok.ru",
            defaults={
                "username": "low_admin",
                "first_name": "rating:3.2,bookings:2,secret:false",
                "last_name": "Low Admin",
            },
        )
        if created:
            low_admin_user.set_password("low123")
            low_admin_user.save()
            self.stdout.write(self.style.SUCCESS("Created low_admin user"))

        # Create superuser for admin interface
        if not User.objects.filter(username="superuser").exists():
            User.objects.create_superuser(
                username="superuser",
                email="superuser@ostrovok.ru",
                password="superuser123",
                first_name="Super",
                last_name="User",
            )
            self.stdout.write(self.style.SUCCESS("Created superuser"))
        else:
            # Update password if superuser already exists
            superuser = User.objects.get(username="superuser")
            superuser.set_password("superuser123")
            superuser.save()
            self.stdout.write(self.style.SUCCESS("Updated superuser password"))

        self.stdout.write(
            self.style.SUCCESS("Test users created successfully!")
        )
