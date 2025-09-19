# users/serializers.py (или общий serializers.py)
from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from products.models import Product
from common.validators import validate_age_for_product

User = get_user_model()


class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=8)

    class Meta:
        model = User
        fields = ("email", "password", "phone_number", "first_name", "last_name", "birthdate")

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User.objects.create_user(password=password, **validated_data)
        return user


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Добавляем birthdate и first_name/last_name в токен
    """
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # добавляем кастомные поля
        if getattr(user, "birthdate", None):
            token["birthdate"] = user.birthdate.isoformat()
        token["first_name"] = user.first_name or ""
        token["last_name"] = user.last_name or ""
        return token


class ProductSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    class Meta:
        model = Product
        fields = ("id", "name", "description", "owner", "created_at")

    def validate(self, attrs):
        # при создании продукта проверяем возраст
        request = self.context.get("request")
        if request and request.method == "POST":
            user = request.user
            validate_age_for_product(user)
        return attrs
