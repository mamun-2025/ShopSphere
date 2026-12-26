

from rest_framework.permissions import BasePermission, IsAdminUser

class IsPaymentOwner(BasePermission):
   """
   Allows customers to access only their own payments.
   
   """
   message = "You do not have permission to access this payment."

   def has_object_permission(self, request, view, obj):

      # Payment Object 
      if hasattr(obj, "user_id"):
         return obj.user_id == request.user.id 

      return False


class IsPaymentOwnerOrAdmin(BasePermission):
   """
   Allow access to the Payment owner or Admin.
   """
   message = "You do not have permission to access this payment."

   def has_object_permission(self, request, view, obj):

      # Admin Access 
      if request.user.is_authenticated and request.user.is_staff:
         return True

      # Payment Owner Access 
      if hasattr(obj, "user_id"):
         return obj.user_id == request.user.id 

      return False

   



