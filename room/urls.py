from rest_framework.routers import DefaultRouter
from .views import RoomViewSet
from django.urls import path,include

router = DefaultRouter()
router.register("", RoomViewSet)

urlpatterns = router.urls
