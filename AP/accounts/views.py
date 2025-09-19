# users/views.py
from rest_framework import generics, permissions, viewsets, status
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from users.serializers import RegistrationSerializer, CustomTokenObtainPairSerializer, ProductSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from products.models import Product
from users.permissions import IsModerator
from confirmation.redis_service import save_confirmation_code, verify_and_delete_code
from rest_framework.decorators import action
import random

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = (permissions.AllowAny,)


class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().select_related("owner")
    serializer_class = ProductSerializer
    permission_classes = (IsModerator,)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


# Confirmation endpoints (example)
from rest_framework.views import APIView


class RequestConfirmationCodeView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request):
        email = request.data.get("email")
        if not email:
            return Response({"detail": "email required"}, status=status.HTTP_400_BAD_REQUEST)
        code = "%06d" % random.randint(0, 999999)
        save_confirmation_code(email, code)
        # В продакшене нужно отправить код по SMS/Email. Здесь просто возвращаем (для dev).
        return Response({"email": email, "code_sent": True})


class VerifyConfirmationCodeView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request):
        email = request.data.get("email")
        code = request.data.get("code")
        if not email or not code:
            return Response({"detail": "email and code required"}, status=status.HTTP_400_BAD_REQUEST)
        ok = verify_and_delete_code(email, code)
        if ok:
            return Response({"verified": True})
        return Response({"verified": False}, status=status.HTTP_400_BAD_REQUEST)
