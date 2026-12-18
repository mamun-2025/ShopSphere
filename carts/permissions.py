

from rest_framework.permissions import BasePermission

class IsCartOwner(BasePermission):
   """
   Allow access only to the owner of a Cart or CartItem.
   """

   message = "You do not have permission to access this cart."

   def has_object_permission(self, request, view, obj):
      if hasattr(obj, "user_id"):
         return obj.user_id == request.user.id 

      if hasattr(obj, "cart"):
         return obj.cart.user_id == request.user.id 

      return False
   