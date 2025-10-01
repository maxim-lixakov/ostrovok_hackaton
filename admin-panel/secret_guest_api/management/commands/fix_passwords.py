"""
Management command to fix user passwords to Django PBKDF2 format.
"""

from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = "Fix user passwords to Django PBKDF2 format"

    def handle(self, *args, **options):
        """Update user passwords to Django PBKDF2 format."""
        with connection.cursor() as cursor:
            # Update guest user
            cursor.execute(
                'UPDATE "user" SET password_hash = %s WHERE email = %s',
                [
                    make_password("guest123"),
                    "guest@example.com",
                ],
            )
            self.stdout.write(
                "Updated guest@example.com password"
            )

            # Update manager user
            cursor.execute(
                'UPDATE "user" SET password_hash = %s WHERE email = %s',
                [
                    make_password("manager123"),
                    "manager@example.com",
                ],
            )
            self.stdout.write(
                "Updated manager@example.com password"
            )

            # Update regular user
            cursor.execute(
                'UPDATE "user" SET password_hash = %s WHERE email = %s',
                [
                    make_password("user123"),
                    "user@example.com",
                ],
            )
            self.stdout.write(
                "Updated user@example.com password"
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully updated all user passwords to Django PBKDF2 format"
            )
        )
