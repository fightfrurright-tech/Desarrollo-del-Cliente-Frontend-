from rest_framework.routers import DefaultRouter
from .views import (
    VegetableViewSet,
    FruitViewSet,
    SweetViewSet
)

router = DefaultRouter()

router.register(r'vegetables', VegetableViewSet)
router.register(r'fruits', FruitViewSet)
router.register(r'sweets', SweetViewSet)

urlpatterns = router.urls
