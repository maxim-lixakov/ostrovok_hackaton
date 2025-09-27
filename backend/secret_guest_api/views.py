from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .serializers import (ApplicationResponseSerializer,
                          EligibilityResponseSerializer, HotelSerializer,
                          LoginRequestSerializer, LoginResponseSerializer,
                          MeResponseSerializer)

# Hardcoded test users
TEST_USERS = {
    "admin@ostrovok.ru": {
        "id": 1,
        "email": "admin@ostrovok.ru",
        "first_name": "Admin",
        "last_name": "User",
        "password": "admin123",
        "ostrovok_rating": 4.8,
        "booking_count": 25,
        "is_secret_guest": True,
    },
    "low_admin@ostrovok.ru": {
        "id": 2,
        "email": "low_admin@ostrovok.ru",
        "first_name": "Low",
        "last_name": "Admin",
        "password": "low123",
        "ostrovok_rating": 3.2,
        "booking_count": 2,
        "is_secret_guest": False,
    },
}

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


@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    """Login endpoint with hardcoded users"""
    serializer = LoginRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"error": "Invalid data"}, status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data["email"]
    password = serializer.validated_data["password"]

    if email not in TEST_USERS:
        return Response(
            {"error": "User not found"}, status=status.HTTP_401_UNAUTHORIZED
        )

    user = TEST_USERS[email]
    if user["password"] != password:
        return Response(
            {"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED
        )

    return Response(
        {
            "token": f"mock-jwt-token-{user['id']}",
            "user": {
                "id": user["id"],
                "email": user["email"],
                "first_name": user["first_name"],
                "last_name": user["last_name"],
            },
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    """Get current user info - hardcoded based on token"""
    # Extract user ID from token (mock implementation)
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer mock-jwt-token-"):
        return Response({"error": "Invalid token"}, status=status.HTTP_401_UNAUTHORIZED)

    try:
        user_id = int(auth_header.replace("Bearer mock-jwt-token-", ""))
    except ValueError:
        return Response(
            {"error": "Invalid token format"}, status=status.HTTP_401_UNAUTHORIZED
        )

    # Find user by ID
    user_data = None
    for user in TEST_USERS.values():
        if user["id"] == user_id:
            user_data = user
            break

    if not user_data:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    return Response(
        {
            "user": {
                "id": user_data["id"],
                "email": user_data["email"],
                "first_name": user_data["first_name"],
                "last_name": user_data["last_name"],
            },
            "profile": {
                "ostrovok_rating": user_data["ostrovok_rating"],
                "booking_count": user_data["booking_count"],
                "is_secret_guest": user_data["is_secret_guest"],
            },
        }
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def check_eligibility(request):
    """Check if user is eligible to become secret guest"""
    # Get user from token
    auth_header = request.headers.get("Authorization", "")
    user_id = int(auth_header.replace("Bearer mock-jwt-token-", ""))

    user_data = None
    for user in TEST_USERS.values():
        if user["id"] == user_id:
            user_data = user
            break

    if not user_data:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    # Check eligibility based on hardcoded criteria
    is_eligible = (
        user_data["ostrovok_rating"] >= 4.0 and user_data["booking_count"] >= 5
    )

    if is_eligible:
        return Response(
            {
                "eligible": True,
                "message": 'Вы подходите для участия в программе "Секретный гость"!',
            }
        )
    else:
        reasons = []
        if user_data["ostrovok_rating"] < 4.0:
            reasons.append(
                f"Рейтинг в Островке должен быть не менее 4.0 (у вас {user_data['ostrovok_rating']:.1f})"
            )
        if user_data["booking_count"] < 5:
            reasons.append(
                f"Количество бронирований должно быть не менее 5 (у вас {user_data['booking_count']})"
            )

        return Response(
            {
                "eligible": False,
                "reasons": reasons,
                "message": "К сожалению, вы пока не подходите для участия в программе",
            }
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def apply_secret_guest(request):
    """Apply to become secret guest"""
    # Get user from token
    auth_header = request.headers.get("Authorization", "")
    user_id = int(auth_header.replace("Bearer mock-jwt-token-", ""))

    user_data = None
    for user in TEST_USERS.values():
        if user["id"] == user_id:
            user_data = user
            break

    if not user_data:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    return Response(
        {
            "message": "Заявка успешно подана",
            "application_id": user_id + 1000,  # Mock application ID
        }
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotels(request):
    """Get available hotels"""
    return Response(TEST_HOTELS)


@api_view(["GET"])
def health(request):
    """Health check endpoint"""
    return Response({"status": "ok"})
