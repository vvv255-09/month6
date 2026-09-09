import random

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from users.models import ConfirmationCode, CustomUser
from users.serializers import (
    RegisterValidateSerializer,
    AuthValidateSerializer,
    ConfirmationSerializer,
)
from rest_framework_simplejwt.views import TokenObtainPairView
from users.serializers import CustomTokenObtainPairSerializer

from django.core.cache import cache

from users.tasks import send_confirmation_email

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class RegistrationAPIView(APIView):
    def post(self, request):
        serializer = RegisterValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = CustomUser.objects.create_user(
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
        )

        code = ''.join(random.choices('0123456789', k=6))
        cache.set(f'confirmation_code:{user.id}', code, timeout=300)

        send_confirmation_email.delay(user.email, code)

        return Response(
            {'user_id': user.id},
            status=status.HTTP_201_CREATED,
        )


class ConfirmUserAPIView(APIView):
    def post(self, request):
        serializer = ConfirmationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = CustomUser.objects.get(id=serializer.validated_data['user_id'])
        user.is_active = True
        user.save()

        cache.delete(f'confirmation_code:{user.id}')

        return Response({'detail': 'Аккаунт подтверждён'})


class AuthorizationAPIView(APIView):
    def post(self, request):
        serializer = AuthValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            user = CustomUser.objects.get(email=serializer.validated_data['email'])
        except CustomUser.DoesNotExist:
            return Response({'detail': 'Неверный email или пароль'}, status=status.HTTP_400_BAD_REQUEST)

        if not user.check_password(serializer.validated_data['password']):
            return Response({'detail': 'Неверный email или пароль'}, status=status.HTTP_400_BAD_REQUEST)

        if not user.is_active:
            return Response({'detail': 'Аккаунт не подтверждён'}, status=status.HTTP_400_BAD_REQUEST)

        return Response({'user_id': user.id, 'email': user.email})