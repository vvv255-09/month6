
from datetime import timedelta

from django.utils import timezone
from rest_framework.permissions import BasePermission


class IsAuth(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)


class IsAnon(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_anonymous)


class CanEditWithIn15Minutes(BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.owner_id != request.user.id:
            return False
        return timezone.now() - obj.created_at <= timedelta(minutes=15)

class IsModerator(BasePermission):
    """
    Модератор — это is_staff=True.
    Может смотреть/редактировать/удалять ЧУЖИЕ продукты (в обход CanEditWithIn15Minutes),
    но не может создавать новые продукты (POST).
    """
    def has_permission(self, request, view):
        is_moderator = bool(
            request.user and request.user.is_authenticated and request.user.is_staff
        )
        if not is_moderator:
            return True  # не модератор — эта проверка его не касается, решают остальные permissions
        return request.method != 'POST'  # модератору можно всё, кроме создания

    def has_object_permission(self, request, view, obj):
        return bool(
            request.user and request.user.is_authenticated and request.user.is_staff
        )