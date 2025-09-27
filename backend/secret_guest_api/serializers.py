from rest_framework import serializers


class LoginRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class LoginResponseSerializer(serializers.Serializer):
    token = serializers.CharField()
    user = serializers.DictField()


class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    email = serializers.EmailField()
    first_name = serializers.CharField(required=False)
    last_name = serializers.CharField(required=False)


class UserProfileSerializer(serializers.Serializer):
    ostrovok_rating = serializers.FloatField()
    booking_count = serializers.IntegerField()
    is_secret_guest = serializers.BooleanField()


class MeResponseSerializer(serializers.Serializer):
    user = UserSerializer()
    profile = UserProfileSerializer()


class EligibilityResponseSerializer(serializers.Serializer):
    eligible = serializers.BooleanField()
    message = serializers.CharField()
    reasons = serializers.ListField(
        child=serializers.CharField(), required=False
    )


class ApplicationResponseSerializer(serializers.Serializer):
    message = serializers.CharField()
    application_id = serializers.IntegerField(required=False)
    status = serializers.CharField(required=False)


class HotelSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    city = serializers.CharField()
    country = serializers.CharField()
    description = serializers.CharField()
    needs_inspection = serializers.BooleanField()
