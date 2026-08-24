from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PregnancyViewSet, KickSectionViewSet, AppointmentViewSet, MedicationViewSet

router = DefaultRouter()
router.register(r'info', PregnancyViewSet, basename='pregnancy-info')
router.register(r'kicks', KickSectionViewSet, basename='pregnancy-kicks')
router.register(r'appointments', AppointmentViewSet, basename='pregnancy-appointments')
router.register(r'medications', MedicationViewSet, basename='pregnancy-medications')

urlpatterns = [
    path('', include(router.urls)),
]
