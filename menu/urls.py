from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RestauranteView, CategoriaViewSet, PlatoViewSet

router = DefaultRouter()
router.register('categorias', CategoriaViewSet, basename='categoria')
router.register('platos', PlatoViewSet, basename='plato')

urlpatterns = [
    path('restaurante/', RestauranteView.as_view()),
    path('', include(router.urls)),
]