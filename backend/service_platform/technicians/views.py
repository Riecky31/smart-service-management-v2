from .models import Technician
from .serializers import TechnicianSerializer
from rest_framework import viewsets

class TechnicianViewSet(viewsets.ModelViewSet):
    queryset = Technician.objects.all()
    serializer_class = TechnicianSerializer