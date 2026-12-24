from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsPhotoOwnerOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj): #authorization

        if request.method in SAFE_METHODS:  # ('GET', 'HEAD', 'OPTION')
            return True

        if request.user.is_staff:  # admin
            return True

        return obj.owner_id == request.user.id