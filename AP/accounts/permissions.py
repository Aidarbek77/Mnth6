# users/permissions.py
from rest_framework import permissions


class IsModerator(permissions.BasePermission):
    """
    Модератор должен иметь is_staff=True.
    Правила:
      - Модератор может просматривать, изменять и удалять чужие продукты.
      - Модератор не может создавать продукты (POST запрещён).
    """

    def has_permission(self, request, view):
        # если метод POST и пользователь is_staff -> запрет
        if request.method == "POST":
            # только обычные авторизованные пользователи (не модераторы) могут POST
            if request.user and request.user.is_authenticated and request.user.is_staff:
                return False
        # далее — для всех остальных методов требуется обычная аутентификация
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        # staff (moderator) может смотреть, изменять, удалять чужие объекты
        if request.user and request.user.is_authenticated and request.user.is_staff:
            return True
        # владельцы могут менять/удалять свои
        try:
            owner = getattr(obj, "owner", None)
            if owner and owner == request.user:
                return True
        except Exception:
            pass
        # для безопасных методов — если аутентифицирован — разрешено
        if request.method in permissions.SAFE_METHODS:
            return True
        # иначе запрещено
        return False
