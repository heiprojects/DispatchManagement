# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from app.views import AgentViewSet, AdminViewSet, RolesViewSet, StationViewSet, GendersViewSet

router = DefaultRouter()
router.register(r'agents', AgentViewSet)
router.register(r'admin', AdminViewSet)
router.register(r'roles', RolesViewSet)
router.register(r'station', StationViewSet)
router.register(r'genders', GendersViewSet)


urlpatterns = [
    path('', include(router.urls)),
]
