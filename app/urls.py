from rest_framework.routers import DefaultRouter
from .views import PaymentRequestViewSet


router = DefaultRouter()
router.register(r"payouts", PaymentRequestViewSet, basename="payout")

urlpatterns = router.urls
