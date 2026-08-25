import re

from django.core.exceptions import ValidationError


def validate_phone_number(value):
    if not re.fullmatch(r'\+?996\d{9}', value):
        raise ValidationError('Номер телефона должен быть в формате 996XXXXXXXXX')
