from rest_framework.routers import DefaultRouter
from .views import HotelViewSet
from django.urls import path,include

router = DefaultRouter()
router.register("", HotelViewSet)

urlpatterns = [
    path('',include(router.urls))
]
