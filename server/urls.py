# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from app.views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


router = DefaultRouter()
router.register(r'agents', AgentViewSet)
router.register(r'admin', AdminViewSet)
router.register(r'roles', RolesViewSet)
router.register(r'station', StationViewSet)
router.register(r'genders', GendersViewSet)
router.register(r'event', EventViewSet)
router.register(r'instrument', InstrumentViewSet)
router.register(r'patient', PatientViewSet)
router.register(r'event-case', EventCaseViewSet)



urlpatterns = [
    path('', include(router.urls)),
    # path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
