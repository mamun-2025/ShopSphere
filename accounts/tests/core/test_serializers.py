
from datetime import date 
from types import SimpleNamespace

from django.test import TestCase
from django.contrib.auth import get_user_model

from accounts.serializers import (
   RegistrationSerializer,
   UserProfileSerializer,
   PasswordChangeSerializer,
)

User = get_user_model()


class RegistrationSerializerTest(TestCase):

   def setUp(self):
      self.valid_data = {
         "username": "newuser",
         "email": "newuser@example.com",
         "first_name": "New",
         "last_name": "User",
         "phone": "01964766244",
         "password": "StrongPassword123!",
         "password2": "StrongPassword123!",
      }

   # 1. Valid Registration data
   def test_valid_registration_data(self):
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertTrue(serializer.is_valid(), serializer.errors)


   # 2. User Creation
   def test_create_user(self):
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertTrue(serializer.is_valid(), serializer.errors)
      user = serializer.save()

      self.assertIsInstance(user, User)
      self.assertEqual(user.username, "newuser")
      self.assertEqual(user.email, "newuser@example.com")


   # 3. Duplicate Username
   def test_duplicate_username(self):
      User.objects.create_user(
         username="newuser",
         email="existing@example.com",
         password="ExistingPassword123!",
      )
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertFalse(serializer.is_valid())
      self.assertIn("username", serializer.errors)


   # 4. Duplicate Email
   def test_duplicate_email(self):
      User.objects.create_user(
         username="existinguser",
         email="newuser@example.com",
         password="ExistingPassword123!",
      )
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertFalse(serializer.is_valid())
      self.assertIn("email", serializer.errors)


   # 5. Case-Insensitive duplicate email
   def test_duplicate_email_case_insensitive(self):
      User.objects.create_user(
         username="existinguser",
         email="NEWUSER@EXAMPLE.COM",
         password="ExistingPassword123!",
      )
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertFalse(serializer.is_valid())
      self.assertIn("email", serializer.errors)


   # 6. Invalid Email 
   def test_invalid_email(self):
      data = self.valid_data.copy()
      data["email"] = "invalid-email"

      serializer = RegistrationSerializer(data=data)

      self.assertFalse(serializer.is_valid())
      self.assertIn("email", serializer.errors)


   # 7. Empty Username
   def test_empty_username(self):
      data = self.valid_data.copy()
      data["username"] = "   "

      serializer = RegistrationSerializer(data=data)

      self.assertFalse(serializer.is_valid())
      self.assertIn("username", serializer.errors)


   # 8. Password Mismatch
   def test_password_mismatch(self):
      data = self.valid_data.copy()
      data["password2"] = "DifferentPassword123!"

      serializer = RegistrationSerializer(data=data)

      self.assertFalse(serializer.is_valid())
      self.assertIn("password2", serializer.errors)


   # 9. Week Password
   def test_week_password(self):
      data = self.valid_data.copy()
      data["password"] = "123"
      data["password2"] = "123"

      serializer = RegistrationSerializer(data=data)

      self.assertFalse(serializer.is_valid())
      self.assertIn("password", serializer.errors)


   # 10. Passwords Fields Are Wrie-Only
   def test_password_fields_are_write_only(self):
      serializer = RegistrationSerializer()

      self.assertTrue(
         serializer.fields["password"].write_only
      )
      self.assertTrue(
         serializer.fields["password2"].write_only
      )


   # 11. Password Is Hashed
   def test_password_is_hashed(self):
      serializer = RegistrationSerializer(
         data=self.valid_data
      )
      self.assertTrue(serializer.is_valid(), serializer.errors)
      user = serializer.save()

      self.assertNotEqual(
         user.password,
         self.valid_data["password"],
      )

      self.assertTrue(
         user.check_password(self.valid_data["password"])
      )

   # 12. Test Password 2 is Not saved
   def test_password2_is_not_saved(self):
      serializer = RegistrationSerializer(
         data=self.valid_data
      )

      self.assertTrue(serializer.is_valid(), serializer.errors)
      user = serializer.save()

      self.assertFalse(hasattr(user, "password2"))


   # 13. Email Normalization
   def test_email_is_normalized(self):
      data = self.valid_data.copy()
      data["email"] = " NEWUSER@EXAMPLE.COM"

      serializer = RegistrationSerializer(data=data)

      self.assertTrue(serializer.is_valid(), serializer.errors)
      self.assertEqual(
         serializer.validated_data["email"],
         "newuser@example.com",
      )


