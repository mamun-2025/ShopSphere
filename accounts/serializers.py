

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework import serializers

User = get_user_model()


class RegistrationSerializer(serializers.ModelSerializer):
   password = serializers.CharField(
      write_only=True,
      required=True,
      style={"input_type": "password"},
   )

   password2 = serializers.CharField(
      write_only=True,
      required=True,
      style={"input_type": "password"},
   )

   email = serializers.EmailField(required=True)

   class Meta:
      model = User

      fields = [
         "id",
         "username",
         "email",
         "first_name",
         "last_name",
         "phone",
         "password",
         "password2",
      ]

      read_only_fields = ["id"]


   def validate_username(self, value):
      value = value.strip()

      if not value:
         raise serializers.ValidationError(
            "Username cannot be empty."
         )

      return value 


   def validate_email(self, value):
      value = value.strip().lower()

      if not value:
         raise serializers.ValidationError(
            "Email cannot be empty"
         )

      if User.objects.filter(email__iexact=value).exists():
         raise serializers.ValidationError(
            "A user with this email already exists."
         )

      return value


   def validate(self, attrs):
      password = attrs.get("password")
      password2 = attrs.get("password2")

      if password != password2:
         raise serializers.ValidationError({
            "password2": "Passwords do not match."
         })

      user = User(
         username=attrs.get("username", ""),
         email=attrs.get("email", ""),
         first_name=attrs.get("first_name", ""),
         last_name=attrs.get("last_name", ""),
      )

      try:
         validate_password(password, user=user)

      except DjangoValidationError as error:
         raise serializers.ValidationError({
            "password": list(error.messages)
         })

      return attrs


   def create(self, validated_data):

      validated_data.pop("password2")

      password = validated_data.pop("password")

      user = User.objects.create_user(
         password=password,
         **validated_data,
      )

      return user 
   

   
class UserProfileSerializer(serializers.ModelSerializer):
   class Meta:
      model = User 
      
      fields = [
         "id",
         "username",
         "email",
         "first_name",
         "last_name",
         "phone",
         "profile_picture",
         "date_of_birth",
         "address",
      ]

      read_only_fields = [
         "id",
         "username",
      ]


   def validate_email(self, value):
      value = value.strip().lower()

      if not value:
         raise serializers.ValidationError(
            "Email cannot be empty"
         )

      existing_user = User.objects.filter(
         email__iexact=value
      ).exclude(
         pk=self.instance.pk
      )

      if existing_user.exists():
         raise serializers.ValidationError(
            "This email is already registered."
         )

      return value 


class PasswordChangeSerializer(serializers.Serializer):
   old_password = serializers.CharField(
      write_only=True,
      required=True,
      style={"input_type": "password"},
   )

   new_password = serializers.CharField(
      write_only=True,
      required=True,
      style={"input_type": "password"},
   )

   confirm_new_password = serializers.CharField(
      write_only=True,
      required=True,
      style={"input_type": "password"}
   )

   def validate_old_password(self, value):
      user = self.context["request"].user 

      if not user.check_password(value):
         raise serializers.ValidationError(
            "Your current password is incorrect."
         )

      return value

   def validate(self, attrs):
      new_password = attrs["new_password"]
      confirm_password = attrs["confirm_new_password"]

      if new_password != confirm_password:
         raise serializers.ValidationError({
            "confirm_new_password":(
               "New passwords do not match."
            )
         })

      user = self.context["request"].user 

      try:
         validate_password(new_password, user=user)

      except DjangoValidationError as error:
         raise serializers.ValidationError({
            "new_password": list(error.messages)
         })

      return attrs

   def save(self, **kwargs):
      user = self.context["request"].user

      user.set_password(
         self.validated_data["new_password"]
      )

      user.save(update_fields=["password"])

      return user 

   