
from rest_framework import serializers

from .models import Payment


class CustomerPaymentSerializer(serializers.ModelSerializer):
   """
   Serializer for customer payment list and detail.
   Exposes only safe payment information.
   """
   class Meta:
      model = Payment
      fields = [
         "payment_reference",
         "amount",
         "currency",
         "method",
         "status",
         "gateway_transaction_id",
         "created_at",
         "updated_at",
      ]

      read_only_fields = fields



class AdminPaymentSerializer(serializers.ModelSerializer):
   """
   Serializer for admin payment list and detail.
   Includes customer and order information.
   """
   username = serializers.CharField(
      source="user.username",
      read_only=True,
   )

   email = serializers.EmailField(
      source="user.email",
      read_only=True,
   )

   order_id = serializers.IntegerField(
      source="order.id",
      read_only=True,
   )

   class Meta:

      model = Payment

      fields = [
         "payment_reference",
         "order_id",
         "username",
         "email",
         "amount",
         "currency",
         "method",
         "status",
         "gateway_transaction_id",
         "created_at",
         "updated_at",
      ]

      read_only_fields = fields

   