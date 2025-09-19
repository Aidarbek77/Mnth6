# common/validators.py
from django.core.exceptions import ValidationError
from datetime import date


def validate_age_for_product(user):
    """
    Проверяет возраст пользователя по birthdate:
    - Если birthdate пустой -> ValidationError("Укажите дату рождения, чтобы создать продукт.")
    - Если возраст < 18 -> ValidationError("Вам должно быть 18 лет, чтобы создать продукт.")
    """
    if not getattr(user, "birthdate", None):
        raise ValidationError("Укажите дату рождения, чтобы создать продукт.")
    today = date.today()
    birth = user.birthdate
    # корректный возраст
    age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    if age < 18:
        raise ValidationError("Вам должно быть 18 лет, чтобы создать продукт.")
    return True
