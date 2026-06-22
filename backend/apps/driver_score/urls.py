from rest_framework.routers import DefaultRouter

from apps.driver_score.views import ComplaintViewSet, DriverScoreViewSet

router = DefaultRouter()
router.register("driver-scores", DriverScoreViewSet, basename="driver-scores")
router.register("complaints", ComplaintViewSet, basename="complaints")
urlpatterns = router.urls
