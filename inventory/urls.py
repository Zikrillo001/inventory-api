from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, WarehouseViewSet, OrderViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet)
router.register("warehouses", WarehouseViewSet)
router.register("orders", OrderViewSet)

urlpatterns = router.urls