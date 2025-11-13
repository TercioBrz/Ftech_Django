
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from vendas.viewsets import *

router = DefaultRouter()
router.register(r'zone', ZoneViewSet)
router.register(r'state',StateViewSet)
router.register(r'city',CityViewSet)
router.register(r'branch',BranchViewSet)
router.register(r'marital_status',MaritalStatusViewSet)
router.register(r'sale-item',SaleItemViewSet)
router.register(r'district',DistrictViewSet)
router.register(r'employee',EmployeeViewSet)
router.register(r'customer',CustomerViewSet)
router.register(r'sale',SaleViewSet)
router.register(r'department',DepartmentViewSet)
router.register(r'product',ProductViewSet)
router.register(r'product-group',ProductGroupViewSet)
router.register(r'supplier',SupplierViewSet)

urlpatterns = router.urls