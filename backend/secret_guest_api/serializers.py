from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Hotel, SecretGuestApplication, UserProfile


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name"]


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            "user",
            "phone",
            "birth_date",
            "ostrovok_rating",
            "booking_count",
            "is_secret_guest",
        ]


class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ["id", "name", "city", "country", "description", "needs_inspection"]


class SecretGuestApplicationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = SecretGuestApplication
        fields = [
            "id",
            "user",
            "status",
            "rejection_reason",
            "created_at",
            "updated_at",
        ]
