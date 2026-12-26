

from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminUserOrReadOnly(BasePermission):
   """
   Allow read-only access to everyone.
   Allow write access only to authenticated staff users.
   """

   def has_permission(self, request, view):

      if request.method in SAFE_METHODS:
         return True

      return bool(
         request.user
         and request.user.is_authenticated
         and request.user.is_staff
      )
