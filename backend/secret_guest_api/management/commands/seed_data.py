from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from secret_guest_api.models import UserProfile, Hotel


class Command(BaseCommand):
    help = 'Seed database with initial data'

    def handle(self, *args, **options):
        # Create test user
        user, created = User.objects.get_or_create(
            email='admin@ostrovok.ru',
            defaults={
                'username': 'admin',
                'first_name': 'Admin',
                'last_name': 'User'
            }
        )
        if created:
            user.set_password('admin123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Created admin user'))

        # Create user profile
        profile, created = UserProfile.objects.get_or_create(
            user=user,
            defaults={
                'phone': '+7 (999) 123-45-67',
                'ostrovok_rating': 4.8,
                'booking_count': 25,
                'is_secret_guest': True
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created user profile'))

        # Create test hotels
        hotels_data = [
            {
                'name': 'Отель "Москва"',
                'city': 'Москва',
                'country': 'Россия',
                'description': 'Прекрасный отель в центре Москвы',
                'needs_inspection': True
            },
            {
                'name': 'Гранд Отель Европа',
                'city': 'Санкт-Петербург',
                'country': 'Россия',
                'description': 'Роскошный отель на Невском проспекте',
                'needs_inspection': True
            },
            {
                'name': 'Hotel California',
                'city': 'Лос-Анджелес',
                'country': 'США',
                'description': 'Знаменитый отель в Голливуде',
                'needs_inspection': False
            }
        ]

        for hotel_data in hotels_data:
            hotel, created = Hotel.objects.get_or_create(
                name=hotel_data['name'],
                defaults=hotel_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created hotel: {hotel.name}'))

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
