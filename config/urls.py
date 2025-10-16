from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from network.views import NetworkNodeViewSet, ProductViewSet

router = routers.DefaultRouter()
router.register(r'nodes', NetworkNodeViewSet, basename='node')
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
