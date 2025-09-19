from rest_framework.exceptions import ValidationError
from datetime import date

def validate_user_age(user):
    if not user.birthdate:
        raise ValidationError("Укажите дату рождения, чтобы создать продукт.")

    age = (date.today() - user.birthdate).days // 365
    if age < 18:
        raise ValidationError("Вам должно быть 18 лет, чтобы создать продукт.")
