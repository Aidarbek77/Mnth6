# project/urls.py
from django.contrib import admin
from django.urls import path, include
from users.views import RegisterView, LoginView, RequestConfirmationCodeView, VerifyConfirmationCodeView
from rest_framework import routers
from products.views import ProductViewSet

router = routers.DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/register/", RegisterView.as_view(), name="register"),
    path("api/auth/login/", LoginView.as_view(), name="token_obtain_pair"),
    path("api/confirm/request/", RequestConfirmationCodeView.as_view(), name="request_code"),
    path("api/confirm/verify/", VerifyConfirmationCodeView.as_view(), name="verify_code"),
    path("api/", include(router.urls)),
    # social auth endpoints (if using social-auth-app-django)
    path("auth/", include("social_django.urls", namespace="social")),
]
