from django.contrib.auth.models import BaseUserManager
from common.validators import validate_phone_number

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Поле email обязательно!")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_active") is not True:
            raise ValueError("Superuser must have is_active=True!")
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True!")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True!")
        return self.create_user(email, password, **extra_fields)


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Поле email обязательно!")
        email = self.normalize_email(email)

        phone_number = extra_fields.get("phone_number")
        if phone_number:
            validate_phone_number(phone_number)   # <-- проверяем формат, если телефон вообще передан

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_active") is not True:
            raise ValueError("Superuser must have is_active=True!")
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True!")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True!")
        if not extra_fields.get("phone_number"):
            raise ValueError("Суперпользователь обязан указать phone_number!")   # <-- новая проверка

        return self.create_user(email, password, **extra_fields)