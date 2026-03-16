from django.contrib import admin
from django.urls import path
from django.urls import include
from rest_framework.routers import DefaultRouter
from customers.views import CustomerViewSet
# from technicians.views import TechnicianViewSet
# from requests.views import ServiceRequestViewSet
# from feedback.views import FeedbackViewSet

router = DefaultRouter()
router.register(r'customers', CustomerViewSet)
# router.register(r'technicians', TechnicianViewSet)
# router.register(r'requests', ServiceRequestViewSet)
# router.register(r'feedback', FeedbackViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]