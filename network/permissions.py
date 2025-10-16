from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsActiveStaff(BasePermission):
    """
    Доступ только для активных сотрудников (is_active=True, is_staff=True).
    """
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_active and user.is_staff)
