from django.core.management.base import BaseCommand
from django.db import connection

from secret_guest_api.models import (
    Booking,
    City,
    Country,
    Criterion,
    CriterionAnswer,
    CriterionAnswerPhoto,
    Hotel,
    Promocode,
    Role,
    User,
    UserRole,
    Visit,
)


class Command(BaseCommand):
    help = "Sync data from existing tables to Django models"

    def handle(self, *args, **options):
        self.stdout.write(
            "Starting data synchronization..."
        )

        with connection.cursor() as cursor:
            # Sync Countries
            self.stdout.write("Syncing countries...")
            cursor.execute(
                "SELECT id, name, created_at, updated_at FROM country"
            )
            countries_data = cursor.fetchall()

            for (
                country_id,
                name,
                created_at,
                updated_at,
            ) in countries_data:
                Country.objects.get_or_create(
                    id=country_id,
                    defaults={
                        "name": name,
                        "created_at": created_at,
                        "updated_at": updated_at,
                    },
                )

            # Sync Cities
            self.stdout.write("Syncing cities...")
            cursor.execute(
                "SELECT id, name, country_id, created_at, updated_at FROM city"
            )
            cities_data = cursor.fetchall()

            for (
                city_id,
                name,
                country_id,
                created_at,
                updated_at,
            ) in cities_data:
                try:
                    country = Country.objects.get(
                        id=country_id
                    )
                    City.objects.get_or_create(
                        id=city_id,
                        defaults={
                            "name": name,
                            "country": country,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except Country.DoesNotExist:
                    self.stdout.write(
                        f"Warning: Country {country_id} not found for city {name}"
                    )

            # Sync Hotels
            self.stdout.write("Syncing hotels...")
            cursor.execute(
                "SELECT id, name, rating, url, city_id, created_at, updated_at "
                "FROM hotel"
            )
            hotels_data = cursor.fetchall()

            for (
                hotel_id,
                name,
                rating,
                url,
                city_id,
                created_at,
                updated_at,
            ) in hotels_data:
                try:
                    city = City.objects.get(id=city_id)
                    Hotel.objects.get_or_create(
                        id=hotel_id,
                        defaults={
                            "name": name,
                            "rating": rating,
                            "url": url,
                            "city": city,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except City.DoesNotExist:
                    self.stdout.write(
                        f"Warning: City {city_id} not found for hotel {name}"
                    )

            # Sync Roles
            self.stdout.write("Syncing roles...")
            cursor.execute(
                "SELECT id, name, created_at, updated_at FROM role"
            )
            roles_data = cursor.fetchall()

            for (
                role_id,
                name,
                created_at,
                updated_at,
            ) in roles_data:
                Role.objects.get_or_create(
                    id=role_id,
                    defaults={
                        "name": name,
                        "created_at": created_at,
                        "updated_at": updated_at,
                    },
                )

            # Sync Users
            self.stdout.write("Syncing users...")
            cursor.execute(
                "SELECT id, email, password_hash, first_name, last_name, phone, "
                'dob, created_at, updated_at FROM "user"'
            )
            users_data = cursor.fetchall()

            for (
                user_id,
                email,
                password_hash,
                first_name,
                last_name,
                phone,
                dob,
                created_at,
                updated_at,
            ) in users_data:
                User.objects.get_or_create(
                    id=user_id,
                    defaults={
                        "email": email,
                        "password_hash": password_hash,
                        "first_name": first_name,
                        "last_name": last_name,
                        "phone": phone,
                        "dob": dob,
                        "created_at": created_at,
                        "updated_at": updated_at,
                        "username": email,  # Use email as username
                        "is_active": True,
                        "is_staff": True,  # Make all users staff for admin access
                    },
                )

            # Sync UserRoles
            self.stdout.write("Syncing user roles...")
            cursor.execute(
                "SELECT user_id, role_id, created_at, updated_at FROM user_role"
            )
            user_roles_data = cursor.fetchall()

            for (
                user_id,
                role_id,
                created_at,
                updated_at,
            ) in user_roles_data:
                try:
                    user = User.objects.get(id=user_id)
                    role = Role.objects.get(id=role_id)
                    UserRole.objects.get_or_create(
                        user=user,
                        role=role,
                        defaults={
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except (
                    User.DoesNotExist,
                    Role.DoesNotExist,
                ):
                    self.stdout.write(
                        f"Warning: User {user_id} or Role {role_id} not found"
                    )

            # Sync Bookings
            self.stdout.write("Syncing bookings...")
            cursor.execute(
                "SELECT id, user_id, hotel_id, since, until, code, status, "
                "created_at, updated_at FROM booking"
            )
            bookings_data = cursor.fetchall()

            for (
                booking_id,
                user_id,
                hotel_id,
                since,
                until,
                code,
                status,
                created_at,
                updated_at,
            ) in bookings_data:
                try:
                    user = User.objects.get(id=user_id)
                    hotel = Hotel.objects.get(id=hotel_id)
                    Booking.objects.get_or_create(
                        id=booking_id,
                        defaults={
                            "user": user,
                            "hotel": hotel,
                            "since": since,
                            "until": until,
                            "code": code,
                            "status": status,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except (
                    User.DoesNotExist,
                    Hotel.DoesNotExist,
                ):
                    self.stdout.write(
                        f"Warning: User {user_id} or Hotel {hotel_id} "
                        f"not found for booking {code}"
                    )

            # Sync Visits
            self.stdout.write("Syncing visits...")
            cursor.execute(
                "SELECT id, booking_id, status, created_at, updated_at FROM visit"
            )
            visits_data = cursor.fetchall()

            for (
                visit_id,
                booking_id,
                status,
                created_at,
                updated_at,
            ) in visits_data:
                try:
                    booking = Booking.objects.get(
                        id=booking_id
                    )
                    Visit.objects.get_or_create(
                        id=visit_id,
                        defaults={
                            "booking": booking,
                            "status": status,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except Booking.DoesNotExist:
                    self.stdout.write(
                        f"Warning: Booking {booking_id} not found for visit {visit_id}"
                    )

            # Sync Criteria
            self.stdout.write("Syncing criteria...")
            cursor.execute(
                "SELECT id, name, description, created_at, updated_at FROM criterion"
            )
            criteria_data = cursor.fetchall()

            for (
                criterion_id,
                name,
                description,
                created_at,
                updated_at,
            ) in criteria_data:
                Criterion.objects.get_or_create(
                    id=criterion_id,
                    defaults={
                        "name": name,
                        "description": description,
                        "created_at": created_at,
                        "updated_at": updated_at,
                    },
                )

            # Sync CriterionAnswers
            self.stdout.write(
                "Syncing criterion answers..."
            )
            cursor.execute(
                "SELECT id, criterion_id, visit_id, rate, comment, "
                "created_at, updated_at FROM criterion_answer"
            )
            criterion_answers_data = cursor.fetchall()

            for (
                answer_id,
                criterion_id,
                visit_id,
                rate,
                comment,
                created_at,
                updated_at,
            ) in criterion_answers_data:
                try:
                    criterion = Criterion.objects.get(
                        id=criterion_id
                    )
                    visit = Visit.objects.get(id=visit_id)
                    CriterionAnswer.objects.get_or_create(
                        id=answer_id,
                        defaults={
                            "criterion": criterion,
                            "visit": visit,
                            "rate": rate,
                            "comment": comment,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except (
                    Criterion.DoesNotExist,
                    Visit.DoesNotExist,
                ):
                    self.stdout.write(
                        f"Warning: Criterion {criterion_id} or Visit {visit_id} "
                        f"not found for answer {answer_id}"
                    )

            # Sync CriterionAnswerPhotos
            self.stdout.write(
                "Syncing criterion answer photos..."
            )
            cursor.execute(
                "SELECT id, criterion_answer_id, s3_url, created_at, updated_at "
                "FROM criterion_answer_photo"
            )
            photos_data = cursor.fetchall()

            for (
                photo_id,
                criterion_answer_id,
                s3_url,
                created_at,
                updated_at,
            ) in photos_data:
                try:
                    criterion_answer = (
                        CriterionAnswer.objects.get(
                            id=criterion_answer_id
                        )
                    )
                    CriterionAnswerPhoto.objects.get_or_create(
                        id=photo_id,
                        defaults={
                            "criterion_answer": criterion_answer,
                            "s3_url": s3_url,
                            "created_at": created_at,
                            "updated_at": updated_at,
                        },
                    )
                except CriterionAnswer.DoesNotExist:
                    self.stdout.write(
                        f"Warning: CriterionAnswer {criterion_answer_id} "
                        f"not found for photo {photo_id}"
                    )

            # Sync Promocodes
            self.stdout.write("Syncing promocodes...")
            cursor.execute(
                "SELECT id, code, discount_percentage, discount_amount, is_active, "
                "valid_from, valid_until, usage_limit, used_count, created_at, "
                "updated_at FROM promocode"
            )
            promocodes_data = cursor.fetchall()

            for (
                promocode_id,
                code,
                discount_percentage,
                discount_amount,
                is_active,
                valid_from,
                valid_until,
                usage_limit,
                used_count,
                created_at,
                updated_at,
            ) in promocodes_data:
                Promocode.objects.get_or_create(
                    id=promocode_id,
                    defaults={
                        "code": code,
                        "discount_percentage": discount_percentage,
                        "discount_amount": discount_amount,
                        "is_active": is_active,
                        "valid_from": valid_from,
                        "valid_until": valid_until,
                        "usage_limit": usage_limit,
                        "used_count": used_count,
                        "created_at": created_at,
                        "updated_at": updated_at,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                "Data synchronization completed!"
            )
        )
