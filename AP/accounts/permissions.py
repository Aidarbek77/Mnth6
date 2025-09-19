from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsModerator(BasePermission):
    def has_permission(self, request, view):
        # Модератор должен быть is_staff=True
        if not request.user.is_authenticated:
            return False
        if request.method == "POST":
            return False  # Модератор не может создавать продукты
        return request.user.is_staff
