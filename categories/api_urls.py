

from rest_framework.routers import DefaultRouter

from .api_views import CategoryViewSet

router = DefaultRouter()

router.register(
   r"",
   CategoryViewSet,
   basename="category",
)

app_name = "categories_api"

urlpatterns = router.urls



"""
GET	/api/categories/	Category list
POST	/api/categories/	Create category
GET	/api/categories/active/	Active categories
GET	/api/categories/1/	Category detail
PUT	/api/categories/1/	Full update
PATCH	/api/categories/1/	Partial update
DELETE	/api/categories/1/	Delete category

1 এখানে উদাহরণ হিসেবে দেওয়া হয়েছে; এটি actual category ID হবে।


"""