from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .serializers import LoginRequestSerializer

# Hardcoded hotels
TEST_HOTELS = [
    {
        "id": 1,
        "name": 'Отель "Москва"',
        "city": "Москва",
        "country": "Россия",
        "description": "Прекрасный отель в центре Москвы",
        "needs_inspection": True,
    },
    {
        "id": 2,
        "name": "Гранд Отель Европа",
        "city": "Санкт-Петербург",
        "country": "Россия",
        "description": "Роскошный отель на Невском проспекте",
        "needs_inspection": True,
    },
    {
        "id": 3,
        "name": "Hotel California",
        "city": "Лос-Анджелес",
        "country": "США",
        "description": "Знаменитый отель в Голливуде",
        "needs_inspection": False,
    },
]


def get_user_profile_data(user):
    """Get user profile data from user's first_name and last_name fields"""
    # Store profile data in user's first_name and last_name as JSON-like
    # strings
    # Format: "rating:4.8,bookings:25,secret:true"
    profile_data = user.first_name or "rating:0.0,bookings:0,secret:false"

    # Parse the profile data
    parts = profile_data.split(",")
    rating = 0.0
    bookings = 0
    is_secret = False

    for part in parts:
        if part.startswith("rating:"):
            rating = float(part.split(":")[1])
        elif part.startswith("bookings:"):
            bookings = int(part.split(":")[1])
        elif part.startswith("secret:"):
            is_secret = part.split(":")[1] == "true"

    return {
        "ostrovok_rating": rating,
        "booking_count": bookings,
        "is_secret_guest": is_secret,
    }


def set_user_profile_data(user, rating, bookings, is_secret):
    """Set user profile data in user's first_name field"""
    profile_data = (
        f"rating:{rating},bookings:{bookings}," f"secret:{str(is_secret).lower()}"
    )
    user.first_name = profile_data
    user.save()


@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    """Login endpoint with Django authentication"""
    serializer = LoginRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"error": "Invalid data"}, status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data["email"]
    password = serializer.validated_data["password"]

    try:
        user = User.objects.get(email=email)
        if user.check_password(password):
            # Get or create token for the user
            token, created = Token.objects.get_or_create(user=user)
            return Response(
                {
                    "token": token.key,
                    "user": {
                        "id": user.id,
                        "email": user.email,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                    },
                }
            )
        else:
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED,
            )
    except User.DoesNotExist:
        return Response(
            {"error": "User not found"},
            status=status.HTTP_401_UNAUTHORIZED,
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    """Get current user info"""
    user = request.user
    profile_data = get_user_profile_data(user)

    return Response(
        {
            "user": {
                "id": user.id,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
            },
            "profile": profile_data,
        }
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def check_eligibility(request):
    """Check if user is eligible to become secret guest"""
    user = request.user
    profile_data = get_user_profile_data(user)

    # Check eligibility based on criteria
    is_eligible = (
        profile_data["ostrovok_rating"] >= 4.0 and profile_data["booking_count"] >= 5
    )

    if is_eligible:
        return Response(
            {
                "eligible": True,
                "message": ('Вы подходите для участия в программе "Секретный гость"!'),
            }
        )
    else:
        reasons = []
        if profile_data["ostrovok_rating"] < 4.0:
            reasons.append(
                f"Рейтинг в Островке должен быть не менее 4.0 "
                f"(у вас {profile_data['ostrovok_rating']:.1f})"
            )
        if profile_data["booking_count"] < 5:
            reasons.append(
                f"Количество бронирований должно быть не менее 5 "
                f"(у вас {profile_data['booking_count']})"
            )

        return Response(
            {
                "eligible": False,
                "reasons": reasons,
                "message": (
                    "К сожалению, вы пока не подходите для участия в программе"
                ),
            }
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def apply_secret_guest(request):
    """Apply to become secret guest"""
    user = request.user
    profile_data = get_user_profile_data(user)

    # Update user to be a secret guest
    set_user_profile_data(
        user,
        profile_data["ostrovok_rating"],
        profile_data["booking_count"],
        True,
    )

    return Response(
        {
            "message": "Заявка успешно подана",
            "application_id": user.id + 1000,
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotels(request):
    """Get available hotels"""
    return Response(TEST_HOTELS)


@api_view(["GET"])
@permission_classes([AllowAny])
def health(request):
    """Health check endpoint"""
    return Response({"status": "ok"})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def profile(request):
    """Get user profile data"""
    # Hardcoded response for now
    profile_data = {
        "id": 1,
        "firstName": "Анна",
        "lastName": "Симонова",
        "middleName": "Михайловноа",
        "email": "anna.smirnova@example.com",
        "phone": "+7 (999) 123-45-67",
        "dateOfBirth": "15.08.1990",
        "registrationDate": "15.03.2024",
        "secretGuestStatus": "Активный секретный гость",
    }
    return Response(profile_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def profile_promocodes(request):
    """Get user promocodes and discounts"""
    # Hardcoded response for now
    promocodes_data = [
        {
            "id": 1,
            "code": "SECRET20",
            "description": "Скидка 20% на следующее бронирование",
            "discount": 20,
            "validUntil": "31.12.2024",
            "isUsed": False,
        },
        {
            "id": 2,
            "code": "WELCOME15",
            "description": "Приветственная скидка для новых участников",
            "discount": 15,
            "validUntil": "30.06.2024",
            "isUsed": True,
        },
        {
            "id": 3,
            "code": "REVIEW10",
            "description": "Бонус за качественный отзыв об отеле",
            "discount": 10,
            "validUntil": "15.05.2024",
            "isUsed": False,
        },
    ]
    return Response(promocodes_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def visit_history(request):
    """Get user visit history as secret guest"""
    # Hardcoded response for now
    visit_history_data = [
        {
            "id": 1,
            "hotelName": "Отель Москва",
            "hotelLocation": "Москва, Россия",
            "visitDate": "15.09.2024",
            "visitPeriod": "15-17 сентября 2024",
            "averageRating": 4.2,
            "status": "completed",
            "estimationUrl": "/estimation/1",
        },
        {
            "id": 2,
            "hotelName": "Гранд Отель Европа",
            "hotelLocation": "Санкт-Петербург, Россия",
            "visitDate": "08.09.2024",
            "visitPeriod": "8-10 сентября 2024",
            "averageRating": 4.7,
            "status": "completed",
            "estimationUrl": "/estimation/2",
        },
        {
            "id": 3,
            "hotelName": "Бизнес Отель Центр",
            "hotelLocation": "Екатеринбург, Россия",
            "visitDate": "01.09.2024",
            "visitPeriod": "1-3 сентября 2024",
            "averageRating": 3.8,
            "status": "completed",
            "estimationUrl": "/estimation/3",
        },
        {
            "id": 4,
            "hotelName": "Отель Урал",
            "hotelLocation": "Челябинск, Россия",
            "visitDate": "25.08.2024",
            "visitPeriod": "25-27 августа 2024",
            "averageRating": 4.5,
            "status": "completed",
            "estimationUrl": "/estimation/4",
        },
        {
            "id": 5,
            "hotelName": "Гостиница Сибирь",
            "hotelLocation": "Новосибирск, Россия",
            "visitDate": "18.08.2024",
            "visitPeriod": "18-20 августа 2024",
            "averageRating": 4.0,
            "status": "completed",
            "estimationUrl": "/estimation/5",
        },
    ]
    return Response(visit_history_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def countries(request):
    """Get list of countries"""
    # Hardcoded response for now
    countries_data = [
        {"id": 1, "name": "Россия", "code": "RU"},
        {"id": 2, "name": "Беларусь", "code": "BY"},
        {"id": 3, "name": "Казахстан", "code": "KZ"},
        {"id": 4, "name": "Турция", "code": "TR"},
        {"id": 5, "name": "Египет", "code": "EG"},
        {"id": 6, "name": "ОАЭ", "code": "AE"},
        {"id": 7, "name": "Таиланд", "code": "TH"},
        {"id": 8, "name": "Испания", "code": "ES"},
        {"id": 9, "name": "Италия", "code": "IT"},
        {"id": 10, "name": "Франция", "code": "FR"},
        {"id": 11, "name": "Германия", "code": "DE"},
        {"id": 12, "name": "Великобритания", "code": "GB"},
        {"id": 13, "name": "США", "code": "US"},
        {"id": 14, "name": "Китай", "code": "CN"},
    ]
    return Response(countries_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def cities(request):
    """Get list of cities for a country"""
    country_id = request.GET.get("country_id")

    # Hardcoded response for now
    cities_data = {
        1: [  # Россия
            {"id": 1, "name": "Москва", "countryId": 1},
            {"id": 2, "name": "Санкт-Петербург", "countryId": 1},
            {"id": 3, "name": "Екатеринбург", "countryId": 1},
            {"id": 4, "name": "Новосибирск", "countryId": 1},
            {"id": 5, "name": "Казань", "countryId": 1},
            {"id": 6, "name": "Нижний Новгород", "countryId": 1},
            {"id": 7, "name": "Челябинск", "countryId": 1},
            {"id": 8, "name": "Самара", "countryId": 1},
        ],
        2: [  # Беларусь
            {"id": 13, "name": "Минск", "countryId": 3},
            {"id": 14, "name": "Гомель", "countryId": 3},
            {"id": 15, "name": "Могилев", "countryId": 3},
        ],
        3: [  # Казахстан
            {"id": 16, "name": "Алматы", "countryId": 4},
            {"id": 17, "name": "Нур-Султан", "countryId": 4},
            {"id": 18, "name": "Шымкент", "countryId": 4},
        ],
        4: [  # Турция
            {"id": 19, "name": "Стамбул", "countryId": 5},
            {"id": 20, "name": "Анкара", "countryId": 5},
            {"id": 21, "name": "Анталья", "countryId": 5},
        ],
    }

    if country_id:
        country_id = int(country_id)
        return Response(cities_data.get(country_id, []))
    else:
        return Response([])


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotels_search(request):
    """Get hotels by country and city with pagination"""
    city = request.GET.get("city")
    page = int(request.GET.get("page", 1))

    # Hardcoded response for specific cities
    # In real implementation, this would use a search engine
    # and be sorted by rating system

    # Define hotels for specific cities
    hotels_by_city = {
        "Москва": [
            {
                "id": 1,
                "name": "Отель Москва Центр",
                "averageRating": 4.5,
                "city": "Москва",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/moscow/",
            },
            {
                "id": 2,
                "name": "Гранд Отель Европа",
                "averageRating": 4.7,
                "city": "Москва",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/moscow-grand-europe/",
            },
            {
                "id": 3,
                "name": "Бизнес Отель Москва",
                "averageRating": 4.2,
                "city": "Москва",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/moscow-business/",
            },
            {
                "id": 4,
                "name": "Отель Москва Плаза",
                "averageRating": 4.8,
                "city": "Москва",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/moscow-plaza/",
            },
            {
                "id": 5,
                "name": "Гостиница Москва",
                "averageRating": 3.9,
                "city": "Москва",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/moscow-gostinitsa/",
            },
        ],
        "Санкт-Петербург": [
            {
                "id": 6,
                "name": "Отель Санкт-Петербург Центр",
                "averageRating": 4.6,
                "city": "Санкт-Петербург",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/spb-center/",
            },
            {
                "id": 7,
                "name": "Гранд Отель Европа СПб",
                "averageRating": 4.4,
                "city": "Санкт-Петербург",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/spb-europe/",
            },
            {
                "id": 8,
                "name": "Отель Невский",
                "averageRating": 4.1,
                "city": "Санкт-Петербург",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/spb-nevsky/",
            },
        ],
        "Екатеринбург": [
            {
                "id": 9,
                "name": "Отель Екатеринбург Центр",
                "averageRating": 4.3,
                "city": "Екатеринбург",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/ekaterinburg-center/",
            },
            {
                "id": 10,
                "name": "Бизнес Отель Урал",
                "averageRating": 4.0,
                "city": "Екатеринбург",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/ekaterinburg-ural/",
            },
        ],
        "Новосибирск": [
            {
                "id": 11,
                "name": "Отель Новосибирск",
                "averageRating": 4.2,
                "city": "Новосибирск",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/novosibirsk/",
            },
            {
                "id": 12,
                "name": "Гостиница Сибирь",
                "averageRating": 3.8,
                "city": "Новосибирск",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/novosibirsk-siberia/",
            },
        ],
        "Казань": [
            {
                "id": 13,
                "name": "Отель Казань Центр",
                "averageRating": 4.4,
                "city": "Казань",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/kazan-center/",
            },
            {
                "id": 14,
                "name": "Гранд Отель Казань",
                "averageRating": 4.1,
                "city": "Казань",
                "country": "Россия",
                "hotelUrl": "https://ostrovok.ru/hotel/kazan-grand/",
            },
        ],
        "Минск": [
            {
                "id": 17,
                "name": "Отель Минск",
                "averageRating": 4.2,
                "city": "Минск",
                "country": "Беларусь",
                "hotelUrl": "https://ostrovok.ru/hotel/minsk/",
            },
            {
                "id": 18,
                "name": "Гостиница Беларусь",
                "averageRating": 4.0,
                "city": "Минск",
                "country": "Беларусь",
                "hotelUrl": "https://ostrovok.ru/hotel/minsk-belarus/",
            },
        ],
    }

    # Get hotels for the specific city, or return empty list
    hotels_data = hotels_by_city.get(city, [])

    # Simulate pagination (5 hotels per page for demo)
    hotels_per_page = 5
    start_index = (page - 1) * hotels_per_page
    end_index = start_index + hotels_per_page
    page_hotels = hotels_data[start_index:end_index]

    # Check if there are more hotels
    has_more = end_index < len(hotels_data)

    # Calculate total pages
    if hotels_data:
        total_pages = (len(hotels_data) + hotels_per_page - 1) // hotels_per_page
    else:
        total_pages = 0

    return Response(
        {
            "hotels": page_hotels,
            "hasMore": has_more,
            "page": page,
            "totalPages": total_pages,
        }
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def reserve_hotel(request):
    """Reserve hotel for secret guest visit"""
    data = request.data
    hotel_id = data.get("hotelId")
    country = data.get("country")
    city = data.get("city")

    # In real implementation, this would:
    # 1. Create a reservation record
    # 2. Send confirmation email
    # 3. Update hotel availability
    # 4. Create secret guest assignment

    print(f"Hotel reserved: ID={hotel_id}, Country={country}, City={city}")
    print(f"User: {request.user}")

    return Response(
        {
            "success": True,
            "message": "Отель успешно зарезервирован для проверки",
            "reservationId": f"RES_{hotel_id}_{request.user.id}",
            "hotelId": hotel_id,
            "country": country,
            "city": city,
            "assignedDate": "2024-10-01",
            "status": "confirmed",
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def active_bookings(request):
    """Get user's active bookings"""
    # Hardcoded response for now
    # In real implementation, this would query the database
    # for active bookings of the current user
    bookings_data = [
        {
            "id": 1,
            "hotelName": "Отель Москва Центр",
            "hotelLocation": "Москва, Россия",
            "checkInDate": "2024-10-15",
            "checkOutDate": "2024-10-17",
            "status": "confirmed",
            "bookingReference": "RES_1_123",
            "reservationUrl": "https://ostrovok.ru/booking/123",
        },
        {
            "id": 2,
            "hotelName": "Гранд Отель Европа",
            "hotelLocation": "Санкт-Петербург, Россия",
            "checkInDate": "2024-10-20",
            "checkOutDate": "2024-10-22",
            "status": "pending",
            "bookingReference": "RES_2_124",
            "reservationUrl": "https://ostrovok.ru/booking/124",
        },
    ]
    return Response(bookings_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def reservation_detail(request, reservation_id):
    """Get reservation details"""
    # Hardcoded response for now
    # In real implementation, this would query the database
    reservation_data = {
        "id": reservation_id,
        "hotelName": "Отель Москва Центр",
        "hotelLocation": "Москва, Россия",
        "checkInDate": "2024-10-15",
        "checkOutDate": "2024-10-17",
        "bookingReference": f"RES_{reservation_id}_123",
        "hotelUrl": "https://ostrovok.ru/hotel/moscow-center/",
        "status": "pending",  # or "ongoing"
    }
    return Response(reservation_data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def check_in(request, reservation_id):
    """Mark reservation as ongoing (check-in)"""
    # In real implementation, this would update the database
    print(f"Check-in request for reservation {reservation_id}")
    print(f"User: {request.user}")

    return Response(
        {
            "success": True,
            "message": "Заселение подтверждено",
            "reservationId": reservation_id,
            "status": "ongoing",
            "checkInTime": "2024-10-15T14:00:00Z",
        }
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def submit_estimation(request):
    """Submit hotel estimation"""
    data = request.data
    reservation_id = data.get("reservationId")
    fields = data.get("fields", [])
    final_recommendation = data.get("finalRecommendation")
    final_comment = data.get("finalComment")

    # In real implementation, this would save to database
    print(f"Estimation submitted for reservation {reservation_id}")
    print(f"User: {request.user}")
    print(f"Fields: {len(fields)} criteria evaluated")
    print(f"Final recommendation: {final_recommendation}")
    print(f"Final comment: {final_comment}")

    # TODO: Generate promocode for user after successful estimation submission
    # In real implementation, this would:
    # 1. Generate a unique promocode (e.g., "SECRET2024_ABC123")
    # 2. Save it to the database with user_id and expiration date
    # 3. Add it to user's promocodes list
    # 4. Send notification email with promocode
    promocode = f"SECRET2024_{request.user.id}_{reservation_id}"
    print(f"Generated promocode for user {request.user.id}: {promocode}")
    print("TODO: Save promocode to database and notify user")

    return Response(
        {
            "success": True,
            "message": "Оценка успешно сохранена",
            "estimationId": f"EST_{reservation_id}_{request.user.id}",
            "reservationId": reservation_id,
            "submittedAt": "2024-10-15T16:30:00Z",
            "promocode": promocode,  # For now, just return the generated code
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def estimation_detail(request, estimation_id):
    """Get detailed estimation for a specific visit"""
    # Hardcoded response for now
    estimation_data = {
        "id": estimation_id,
        "hotelName": "Отель Москва",
        "hotelLocation": "Москва, Россия",
        "visitDate": "15.09.2024",
        "visitPeriod": "15-17 сентября 2024",
        "averageRating": 4.2,
        "fields": [
            {
                "id": "photo_match",
                "name": "Соответствие фото и описания",
                "rating": 4,
                "comment": (
                    "Номер полностью соответствует фотографиям на сайте. "
                    "Все зоны выглядят как на карточке."
                ),
                "additionalInfo": "Фото приложены",
            },
            {
                "id": "room_cleanliness",
                "name": "Чистота номера при заезде",
                "rating": 5,
                "comment": "Номер идеально чистый, постель свежая, никаких запахов.",
                "additionalInfo": "Фото/видео приложены",
            },
            {
                "id": "bathroom_cleanliness",
                "name": "Чистота санузла",
                "rating": 4,
                "comment": "Санузел чистый, все расходники в наличии.",
                "additionalInfo": "Фото приложены",
            },
            {
                "id": "technical_condition",
                "name": "Техническое состояние номера",
                "rating": 3,
                "comment": "Все работает, но кондиционер шумит.",
                "additionalInfo": "Неисправности: шумный кондиционер",
            },
            {
                "id": "noise_insulation",
                "name": "Шум и звукоизоляция",
                "rating": 4,
                "comment": "Хорошая звукоизоляция, шума с улицы не слышно.",
                "additionalInfo": "Уровень шума: 35 дБ",
            },
            {
                "id": "bed_linen",
                "name": "Кровать и постельные принадлежности",
                "rating": 5,
                "comment": "Отличный матрас, качественное белье, подушки удобные.",
                "additionalInfo": "Качество: премиум",
            },
            {
                "id": "temperature_ventilation",
                "name": "Температура и вентиляция",
                "rating": 4,
                "comment": "Температура регулируется хорошо, сквозняков нет.",
                "additionalInfo": "Настройка: автоматическая",
            },
            {
                "id": "lighting",
                "name": "Освещение",
                "rating": 4,
                "comment": "Достаточное освещение, есть прикроватные лампы.",
                "additionalInfo": "Тип: LED",
            },
            {
                "id": "wifi",
                "name": "Интернет (Wi-Fi)",
                "rating": 5,
                "comment": "Быстрый и стабильный интернет.",
                "additionalInfo": "Скорость: 85 Mbps",
            },
            {
                "id": "water_plumbing",
                "name": "Вода и сантехника",
                "rating": 4,
                "comment": "Хорошее давление, стабильная температура.",
                "additionalInfo": "Давление: нормальное",
            },
            {
                "id": "room_amenities",
                "name": "Удобства в номере",
                "rating": 4,
                "comment": "Все необходимое есть: чайник, сейф, фен, мини-бар.",
                "additionalInfo": "Наличие: полный набор",
            },
            {
                "id": "cleaning_during_stay",
                "name": "Уборка во время проживания",
                "rating": 5,
                "comment": "Ежедневная качественная уборка, соблюдение просьб.",
                "additionalInfo": "Частота: ежедневно",
            },
            {
                "id": "checkin",
                "name": "Заселение (Check-in)",
                "rating": 4,
                "comment": "Быстрое заселение, приветливый персонал.",
                "additionalInfo": "Время: 5 минут",
            },
            {
                "id": "checkout",
                "name": "Выселение (Check-out)",
                "rating": 5,
                "comment": "Мгновенное выселение, счет корректный.",
                "additionalInfo": "Время: 2 минуты",
            },
            {
                "id": "problem_resolution",
                "name": "Работа с запросами/проблемами",
                "rating": 4,
                "comment": "Быстро реагируют на запросы, решают проблемы.",
                "additionalInfo": "Время ответа: 15 минут",
            },
            {
                "id": "staff_service",
                "name": "Персонал и сервис",
                "rating": 5,
                "comment": "Очень дружелюбный и компетентный персонал.",
                "additionalInfo": "Языки: русский, английский",
            },
            {
                "id": "breakfast_food",
                "name": "Завтрак/питание",
                "rating": 4,
                "comment": "Вкусный завтрак, хороший выбор блюд.",
                "additionalInfo": "Фото линии приложены",
            },
            {
                "id": "common_areas",
                "name": "Общие зоны",
                "rating": 4,
                "comment": "Чистые лобби и коридоры, хорошая навигация.",
                "additionalInfo": "Состояние: отличное",
            },
            {
                "id": "security",
                "name": "Безопасность",
                "rating": 5,
                "comment": "Хорошее освещение, работают камеры, охрана 24/7.",
                "additionalInfo": "Охрана: круглосуточно",
            },
            {
                "id": "accessibility",
                "name": "Доступность для маломобильных",
                "rating": 3,
                "comment": "Есть пандусы, но лифт узковат.",
                "additionalInfo": "Пандусы: есть, лифт: ограничен",
            },
            {
                "id": "location_transport",
                "name": "Локация и транспортная доступность",
                "rating": 5,
                "comment": "Отличное расположение, близко к метро.",
                "additionalInfo": "До метро: 3 минуты",
            },
            {
                "id": "parking",
                "name": "Парковка",
                "rating": 4,
                "comment": "Есть парковка, безопасная, но платная.",
                "additionalInfo": "Стоимость: 500 руб/день",
            },
            {
                "id": "spa_fitness",
                "name": "SPA/фитнес/бассейн",
                "rating": 4,
                "comment": "Хороший фитнес-зал, бассейн чистый.",
                "additionalInfo": "Часы работы: 6:00-23:00",
            },
            {
                "id": "business_services",
                "name": "Бизнес-сервисы",
                "rating": 3,
                "comment": "Есть коворкинг, но мало розеток.",
                "additionalInfo": "Коворкинг: есть, розетки: мало",
            },
            {
                "id": "policies_transparency",
                "name": "Политики и прозрачность",
                "rating": 4,
                "comment": "Все прозрачно, никаких скрытых платежей.",
                "additionalInfo": "Депозит: 2000 руб",
            },
            {
                "id": "privacy",
                "name": "Приватность",
                "rating": 5,
                "comment": "Отличная звукоизоляция, плотные шторы.",
                "additionalInfo": "Шумоизоляция: отличная",
            },
            {
                "id": "smells",
                "name": "Запахи",
                "rating": 4,
                "comment": "Никаких неприятных запахов.",
                "additionalInfo": "Запахи: отсутствуют",
            },
            {
                "id": "ecology_sustainability",
                "name": "Экология/устойчивость",
                "rating": 3,
                "comment": "Есть раздельный сбор, но мини-бутылки в номере.",
                "additionalInfo": "Раздельный сбор: есть",
            },
            {
                "id": "price_quality",
                "name": "Соотношение цена/качество",
                "rating": 4,
                "comment": "Хорошее соотношение за такую цену.",
                "additionalInfo": "Цена: 8000 руб/ночь",
            },
        ],
        "finalComment": (
            "В целом отель хороший, но есть несколько моментов для улучшения. "
            "Персонал отличный, номера чистые, но техническое состояние можно "
            "улучшить. Рекомендую для деловых поездок."
        ),
        "recommendation": "approved",
    }
    return Response(estimation_data)
