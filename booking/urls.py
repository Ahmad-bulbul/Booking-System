from rest_framework.routers import DefaultRouter
from .views import bookingviewset



router = DefaultRouter()
router.register("",bookingviewset)


urlpatterns = router.urls