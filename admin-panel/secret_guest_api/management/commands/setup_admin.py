import sys

from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Setup admin panel without creating tables"

    def handle(self, *args, **options):
        self.stdout.write("Setting up admin panel...")

        try:
            # Mark all migrations as applied without running them
            self.stdout.write(
                "Marking migrations as applied..."
            )
            call_command(
                "migrate", "--fake-initial", verbosity=0
            )

            # Collect static files
            self.stdout.write("Collecting static files...")
            call_command(
                "collectstatic", "--noinput", verbosity=0
            )

            # Create superuser if it doesn't exist
            self.stdout.write("Creating superuser...")
            try:
                call_command(
                    "createsuperuser",
                    "--noinput",
                    "--username",
                    "admin",
                    "--email",
                    "admin@example.com",
                    verbosity=0,
                )
                self.stdout.write(
                    "Superuser created successfully"
                )
            except Exception:
                self.stdout.write(
                    "Superuser already exists or error occurred"
                )

            self.stdout.write(
                self.style.SUCCESS(
                    "Admin panel setup completed successfully!"
                )
            )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f"Error during setup: {e}")
            )
            sys.exit(1)
