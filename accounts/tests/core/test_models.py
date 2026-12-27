
from django.test import TestCase
from django.contrib.auth import get_user_model
from datetime import date 

User = get_user_model()

class UserModelTest(TestCase):

   def setUp(self):
      self.user = User.objects.create_user(
         username="testuser",
         email="test@example.com",
         password="StrongPassword123!",
         first_name="Test",
         last_name="User",
         phone="01964766244",
         date_of_birth=date(1999, 7, 10),
         address="Dhaka, Bangladesh",
      )

   # 1. Test User Creation
   def test_user_creation(self):
      self.assertIsNotNone(self.user.pk)
      self.assertEqual(self.user.username, "testuser")


   # 2. Test Custom Fields
   def test_user_custom_fields(self):
      self.assertEqual(self.user.phone, "01964766244")
      self.assertEqual(self.user.date_of_birth, date(1999, 7, 10))
      self.assertEqual(self.user.address, "Dhaka, Bangladesh")


   # 3. Test Default Optional Fields 
   def test_default_optional_fields_values(self):
      user = User.objects.create_user(
         username="anotheruser",
         password="AnotherStrongPassword123!",
      )
      self.assertEqual(user.phone, "")
      self.assertIsNone(user.date_of_birth)
      self.assertIsNone(user.profile_picture.name)
      self.assertEqual(user.address, "")


   # 4. Test Password Hashing
   def test_password_is_hashed(self):
      self.assertNotEqual(
         self.user.password,
         "StrongPassword123!",
      )

 
   # 5. Test Password Verification
   def test_check_password(self):
      self.assertTrue(
         self.user.check_password("StrongPassword123!")
      )
      self.assertFalse(
         self.user.check_password("WrongPassword123!")
      )


   # 6. Test String Representation
   def test_user_string_representation(self):
      self.assertEqual(
         str(self.user),
         "testuser",
      )


   # 7. Test Superuser Creation
   def test_superuser_creation(self):
      admin = User.objects.create_superuser(
         username="admin",
         email="admin@example.com",
         password="AdminStrongPassword123!",
      )
      self.assertTrue(admin.is_staff)
      self.assertTrue(admin.is_superuser)
      self.assertTrue(admin.is_active)




      
