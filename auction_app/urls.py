from rest_framework.routers import DefaultRouter
from .views import CarViewSet, AuctionViewSet, BidViewSet, FeedbackViewSet

router = DefaultRouter()
router.register(r'cars', CarViewSet)
router.register(r'auctions', AuctionViewSet)
router.register(r'bids', BidViewSet)
router.register(r'feedback', FeedbackViewSet)

urlpatterns = router.urls