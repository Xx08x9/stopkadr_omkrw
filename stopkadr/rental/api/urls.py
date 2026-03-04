from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, SubCategoryViewSet
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import FilmViewSet, ReviewViewSet

router = DefaultRouter()
router.register('category', CategoryViewSet)
router.register('subcategory', SubCategoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

router = DefaultRouter()
router.register(r'films', FilmViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]