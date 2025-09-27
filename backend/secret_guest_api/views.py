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
        "lastName": "Смирнова",
        "middleName": "Владимировна",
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
            "reviewCount": 15,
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
            "reviewCount": 8,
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
            "reviewCount": 12,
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
            "reviewCount": 6,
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
            "reviewCount": 9,
            "status": "completed",
            "estimationUrl": "/estimation/5",
        },
    ]
    return Response(visit_history_data)
