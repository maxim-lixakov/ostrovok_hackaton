"""
Management command to generate realistic data for hotel testing.
"""

import random
from datetime import date, datetime, timedelta

from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = "Generate realistic hotel data for testing"

    def add_arguments(self, parser):
        parser.add_argument(
            "--hotel-id",
            type=int,
            default=9,
            help="Hotel ID to generate data for (default: 9 - Птица-Синица)",
        )

    def handle(self, *args, **options):
        hotel_id = options["hotel_id"]

        self.stdout.write(f"Generating data for hotel ID: {hotel_id}")

        # Generate 10 users with criteria answers
        self.generate_users_with_criteria(hotel_id)

        # Generate test user Максим Ликсаков without criteria
        self.generate_test_user(hotel_id)

        self.stdout.write(self.style.SUCCESS("Successfully generated hotel data!"))

    def generate_users_with_criteria(self, hotel_id):
        """Generate 10 users with realistic criteria answers."""

        # Realistic user data for Moscow hotel
        users_data = [
            {
                "first_name": "Анна",
                "last_name": "Петрова",
                "email": "anna.petrova@mail.ru",
                "phone": "+7 916 123 45 67",
                "dob": "1985-03-15",
                "username": "anna_petrova_1985",
            },
            {
                "first_name": "Дмитрий",
                "last_name": "Смирнов",
                "email": "dmitry.smirnov@gmail.com",
                "phone": "+7 903 234 56 78",
                "dob": "1992-07-22",
                "username": "dmitry_smirnov_1992",
            },
            {
                "first_name": "Елена",
                "last_name": "Козлова",
                "email": "elena.kozlova@yandex.ru",
                "phone": "+7 925 345 67 89",
                "dob": "1988-11-08",
                "username": "elena_kozlova_1988",
            },
            {
                "first_name": "Алексей",
                "last_name": "Волков",
                "email": "alexey.volkov@outlook.com",
                "phone": "+7 917 456 78 90",
                "dob": "1990-05-12",
                "username": "alexey_volkov_1990",
            },
            {
                "first_name": "Мария",
                "last_name": "Новикова",
                "email": "maria.novikova@rambler.ru",
                "phone": "+7 909 567 89 01",
                "dob": "1987-09-30",
                "username": "maria_novikova_1987",
            },
            {
                "first_name": "Сергей",
                "last_name": "Морозов",
                "email": "sergey.morozov@mail.ru",
                "phone": "+7 915 678 90 12",
                "dob": "1993-12-03",
                "username": "sergey_morozov_1993",
            },
            {
                "first_name": "Ольга",
                "last_name": "Павлова",
                "email": "olga.pavlova@gmail.com",
                "phone": "+7 926 789 01 23",
                "dob": "1986-01-18",
                "username": "olga_pavlova_1986",
            },
            {
                "first_name": "Игорь",
                "last_name": "Соколов",
                "email": "igor.sokolov@yandex.ru",
                "phone": "+7 918 890 12 34",
                "dob": "1991-08-25",
                "username": "igor_sokolov_1991",
            },
            {
                "first_name": "Наталья",
                "last_name": "Лебедева",
                "email": "natalya.lebedeva@outlook.com",
                "phone": "+7 904 901 23 45",
                "dob": "1989-04-14",
                "username": "natalya_lebedeva_1989",
            },
            {
                "first_name": "Владимир",
                "last_name": "Кузнецов",
                "email": "vladimir.kuznetsov@mail.ru",
                "phone": "+7 912 012 34 56",
                "dob": "1984-10-07",
                "username": "vladimir_kuznetsov_1984",
            },
        ]

        with connection.cursor() as cursor:
            for i, user_data in enumerate(users_data):
                # Make email and username unique
                timestamp = int(datetime.now().timestamp())
                email_parts = user_data["email"].split("@")
                unique_email = f"{email_parts[0]}{timestamp}{i}@{email_parts[1]}"
                unique_username = f"{user_data['username']}_{timestamp}{i}"

                # Create user
                cursor.execute(
                    """
                    INSERT INTO "user" (first_name, last_name, email, phone, dob,
                                       username, password_hash, is_active, date_joined)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    RETURNING id
                    """,
                    [
                        user_data["first_name"],
                        user_data["last_name"],
                        unique_email,
                        user_data["phone"],
                        user_data["dob"],
                        unique_username,
                        "dummy_hash",  # We'll use dummy hash for test users
                        True,
                        datetime.now(),
                    ],
                )
                user_id = cursor.fetchone()[0]

                # Create booking
                check_in = date.today() - timedelta(days=random.randint(30, 90))
                check_out = check_in + timedelta(days=random.randint(1, 5))
                booking_code = f"BK{user_id:06d}{i:03d}"

                cursor.execute(
                    """
                    INSERT INTO booking (user_id, hotel_id, since, until, code, status)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    RETURNING id
                    """,
                    [user_id, hotel_id, check_in, check_out, booking_code, "completed"],
                )
                booking_id = cursor.fetchone()[0]

                # Create visit
                cursor.execute(
                    """
                    INSERT INTO visit (booking_id, status)
                    VALUES (%s, %s)
                    RETURNING id
                    """,
                    [booking_id, "completed"],
                )
                visit_id = cursor.fetchone()[0]

                # Generate criteria answers
                self.generate_criteria_answers(cursor, visit_id, i)

    def generate_criteria_answers(self, cursor, visit_id, user_index):
        """Generate realistic criteria answers based on user index for variety."""

        # Different rating patterns for different users to create variety
        rating_patterns = [
            # User 0: Very positive experience
            [
                5,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                4,
                4,
                3,
                4,
                4,
                5,
                4,
                4,
                5,
                5,
            ],
            # User 1: Good experience with minor issues
            [
                4,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                3,
                3,
                3,
                4,
                4,
                3,
                3,
                4,
                4,
            ],
            # User 2: Excellent experience
            [
                5,
                5,
                5,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                5,
                4,
                4,
                4,
                5,
                5,
                4,
                4,
                5,
                5,
            ],
            # User 3: Good with some noise issues
            [
                4,
                4,
                4,
                4,
                2,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                3,
                3,
                3,
                3,
                4,
                4,
                3,
                3,
                4,
                4,
            ],
            # User 4: Very satisfied
            [
                5,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                4,
                4,
                3,
                4,
                4,
                5,
                4,
                4,
                5,
                5,
            ],
            # User 5: Good experience
            [
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                3,
                3,
                3,
                4,
                4,
                3,
                3,
                4,
                4,
            ],
            # User 6: Excellent with minor issues
            [
                5,
                5,
                5,
                4,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                4,
                4,
                3,
                4,
                4,
                5,
                4,
                4,
                5,
                5,
            ],
            # User 7: Good experience
            [
                4,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                4,
                3,
                3,
                3,
                3,
                4,
                4,
                3,
                3,
                4,
                4,
            ],
            # User 8: Very positive
            [
                5,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                4,
                5,
                5,
                5,
                5,
                5,
                4,
                5,
                5,
                5,
                4,
                4,
                3,
                4,
                4,
                5,
                4,
                4,
                5,
                5,
            ],
            # User 9: Good with some service issues
            [
                4,
                4,
                4,
                4,
                3,
                4,
                4,
                4,
                3,
                4,
                4,
                3,
                4,
                4,
                3,
                4,
                4,
                4,
                4,
                4,
                3,
                3,
                3,
                3,
                4,
                4,
                3,
                3,
                4,
                4,
            ],
        ]

        # Comments that correspond to ratings
        comment_templates = {
            5: [
                "Отличное качество, все соответствует описанию",
                "Прекрасный сервис, очень доволен",
                "Все на высшем уровне, рекомендую",
                "Превосходное обслуживание и условия",
                "Очень понравилось, вернусь снова",
            ],
            4: [
                "Хорошее качество, есть небольшие замечания",
                "В целом доволен, но есть что улучшить",
                "Неплохо, но ожидал немного больше",
                "Хороший сервис, небольшие недочеты",
                "Вполне приемлемо, рекомендую",
            ],
            3: [
                "Средний уровень, есть проблемы",
                "Не очень доволен, много недочетов",
                "Ожидал большего, есть нарекания",
                "Средне, есть что улучшать",
                "Не впечатлило, но терпимо",
            ],
            2: [
                "Плохое качество, много проблем",
                "Очень недоволен, не рекомендую",
                "Много недочетов, плохой сервис",
                "Низкое качество обслуживания",
                "Разочарован, не вернусь",
            ],
        }

        ratings = rating_patterns[user_index % len(rating_patterns)]

        for criterion_id in range(1, 31):  # 30 criteria
            rating = ratings[criterion_id - 1]

            # Get appropriate comments based on rating
            comments = comment_templates.get(rating, comment_templates[3])
            comment = random.choice(comments)

            # Add specific details based on criterion
            comment = self.add_criterion_specific_comment(criterion_id, rating, comment)

            cursor.execute(
                """
                INSERT INTO criterion_answer (criterion_id, visit_id, rate, comment,
                                            created_at)
                VALUES (%s, %s, %s, %s, %s)
                """,
                [
                    criterion_id,
                    visit_id,
                    rating,
                    comment,
                    datetime.now() - timedelta(days=random.randint(1, 30)),
                ],
            )

    def add_criterion_specific_comment(self, criterion_id, rating, base_comment):
        """Add specific details based on criterion type."""

        specific_details = {
            1: " Фото полностью соответствуют реальности.",
            2: " Номер был чистый, постель свежая.",
            3: " Санузел в отличном состоянии.",
            4: " Вся техника работает исправно.",
            5: " Тихий номер, хорошая звукоизоляция.",
            6: " Удобная кровать, качественное белье.",
            7: " Температура комфортная, кондиционер работает.",
            8: " Хорошее освещение, удобные выключатели.",
            9: " Wi-Fi быстрый и стабильный.",
            10: " Горячая вода есть, давление нормальное.",
            11: " Все удобства в наличии.",
            12: " Уборка качественная и регулярная.",
            13: " Быстрое заселение, вежливый персонал.",
            14: " Быстрый выезд, без проблем.",
            15: " Проблемы решаются оперативно.",
            16: " Персонал дружелюбный и компетентный.",
            17: " Завтрак разнообразный и вкусный.",
            18: " Общие зоны чистые и ухоженные.",
            19: " Безопасность на высоком уровне.",
            20: " Доступность для всех гостей.",
            21: " Удобное расположение, близко к метро.",
            22: " Парковка есть, места достаточно.",
            23: " Дополнительные услуги на уровне.",
            24: " Бизнес-услуги доступны.",
            25: " Прозрачные условия, без скрытых платежей.",
            26: " Хорошая приватность и тишина.",
            27: " Приятная атмосфера, без посторонних запахов.",
            28: " Экологичный подход к обслуживанию.",
            29: " Отличное соотношение цены и качества.",
            30: " Рекомендую этот отель друзьям.",
        }

        return base_comment + specific_details.get(criterion_id, "")

    def generate_test_user(self, hotel_id):
        """Generate test user Максим Ликсаков without criteria answers."""

        with connection.cursor() as cursor:
            # Create test user
            cursor.execute(
                """
                INSERT INTO "user" (first_name, last_name, email, phone, dob,
                                   username, password_hash, is_active, date_joined)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                [
                    "Максим",
                    "Ликсаков",
                    "lixakov@gmail.com",
                    "+7 977 120 17 05",
                    "2001-05-17",
                    "maxim_liksakov_2001",
                    "dummy_hash",
                    True,
                    datetime.now(),
                ],
            )
            user_id = cursor.fetchone()[0]

            # Create booking (recent, no criteria answers yet)
            check_in = date.today() - timedelta(days=5)
            check_out = check_in + timedelta(days=2)
            booking_code = f"BK{user_id:06d}999"

            cursor.execute(
                """
                INSERT INTO booking (user_id, hotel_id, since, until, code, status)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                [user_id, hotel_id, check_in, check_out, booking_code, "completed"],
            )
            booking_id = cursor.fetchone()[0]

            # Create visit (completed but no criteria answers)
            cursor.execute(
                """
                INSERT INTO visit (booking_id, status)
                VALUES (%s, %s)
                RETURNING id
                """,
                [booking_id, "completed"],
            )
            # No criteria answers for this user as requested
