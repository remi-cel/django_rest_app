from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MessageViewSet
from .views import LoginsViewSet
router=DefaultRouter()
router.register(r'messages', MessageViewSet, basename='message')
router.register(r'logins', LoginsViewSet, basename='logins')
urlpatterns = [
    path('', include(router.urls)),
]