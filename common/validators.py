import re
from django.core.exceptions import ValidationError
from datetime import date
from rest_framework.exceptions import ValidationError


def validate_age_from_token(birthdate_str):
    if not birthdate_str:
        raise ValidationError("Укажите дату рождения, чтобы создать продукт.")

    birthdate = date.fromisoformat(birthdate_str)
    today = date.today()
    age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

    if age < 18:
        raise ValidationError("Вам должно быть 18 лет, чтобы создать продукт.")

    return birthdate

def validate_phone_number(value):
    if not re.fullmatch(r'\+?996\d{9}', value):
        raise ValidationError('Номер телефона должен быть в формате 996XXXXXXXXX')
