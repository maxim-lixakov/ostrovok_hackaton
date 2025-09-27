import random

from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import Hotel, SecretGuestApplication, UserProfile
from .serializers import (HotelSerializer, SecretGuestApplicationSerializer,
                          UserProfileSerializer, UserSerializer)


@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    """Login endpoint"""
    email = request.data.get("email")
    password = request.data.get("password")

    if not email or not password:
        return Response(
            {"error": "Email and password required"}, status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user = User.objects.get(email=email)
        if user.check_password(password):
            return Response(
                {"token": "mock-jwt-token", "user": UserSerializer(user).data}
            )
        else:
            return Response(
                {"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED
            )
    except User.DoesNotExist:
        return Response(
            {"error": "User not found"}, status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    """Get current user info"""
    try:
        profile = UserProfile.objects.get(user=request.user)
        return Response(
            {
                "user": UserSerializer(request.user).data,
                "profile": UserProfileSerializer(profile).data,
            }
        )
    except UserProfile.DoesNotExist:
        # Create profile if doesn't exist
        profile = UserProfile.objects.create(
            user=request.user,
            ostrovok_rating=random.uniform(3.0, 5.0),
            booking_count=random.randint(0, 50),
        )
        return Response(
            {
                "user": UserSerializer(request.user).data,
                "profile": UserProfileSerializer(profile).data,
            }
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def check_eligibility(request):
    """Check if user is eligible to become secret guest"""
    try:
        profile = UserProfile.objects.get(user=request.user)

        # Mock eligibility criteria
        is_eligible = (
            profile.ostrovok_rating >= 4.0
            and profile.booking_count >= 5
            and profile.birth_date is not None
            and len(profile.phone) > 0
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
            if profile.ostrovok_rating < 4.0:
                reasons.append(
                    f"Рейтинг в Островке должен быть не менее 4.0 (у вас {profile.ostrovok_rating:.1f})"
                )
            if profile.booking_count < 5:
                reasons.append(
                    f"Количество бронирований должно быть не менее 5 (у вас {profile.booking_count})"
                )
            if not profile.birth_date:
                reasons.append("Необходимо указать дату рождения в личном кабинете")
            if not profile.phone:
                reasons.append("Необходимо указать номер телефона в личном кабинете")

            return Response(
                {
                    "eligible": False,
                    "reasons": reasons,
                    "message": "К сожалению, вы пока не подходите для участия в программе",
                }
            )

    except UserProfile.DoesNotExist:
        return Response(
            {
                "eligible": False,
                "reasons": ["Профиль пользователя не найден"],
                "message": "Ошибка при проверке профиля",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def apply_secret_guest(request):
    """Apply to become secret guest"""
    try:
        profile = UserProfile.objects.get(user=request.user)

        # Check if already applied
        existing_application = SecretGuestApplication.objects.filter(
            user=request.user
        ).first()
        if existing_application:
            return Response(
                {"message": "Заявка уже подана", "status": existing_application.status}
            )

        # Create new application
        application = SecretGuestApplication.objects.create(user=request.user)

        return Response(
            {"message": "Заявка успешно подана", "application_id": application.id}
        )

    except UserProfile.DoesNotExist:
        return Response(
            {"error": "Профиль пользователя не найден"},
            status=status.HTTP_400_BAD_REQUEST,
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotels(request):
    """Get available hotels"""
    hotels = Hotel.objects.filter(needs_inspection=True)
    serializer = HotelSerializer(hotels, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def health(request):
    """Health check endpoint"""
    return Response({"status": "ok"})
