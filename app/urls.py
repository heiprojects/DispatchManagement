"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from app.views import (
    AgentViewSet,
    AdminViewSet,
    RolesViewSet,
    StationViewSet,
    GendersViewSet,
    EventViewSet,
    PatientViewSet,
    ChiefComplaintViewSet,
    admin_login
)

router = DefaultRouter()
router.register(r'agents', AgentViewSet)
router.register(r'admin', AdminViewSet)
router.register(r'roles', RolesViewSet)
router.register(r'station', StationViewSet)
router.register(r'genders', GendersViewSet)
router.register(r'event', EventViewSet)
router.register(r'patient', PatientViewSet)
router.register(r'chief_complaint', ChiefComplaintViewSet)

urlpatterns = [
    path('api/admin/login/', admin_login, name='admin-login'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]