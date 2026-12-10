from django.db import transaction
from rest_framework import viewsets, filters
from .models import Doctor
from .serializers import DoctorSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by('id')
    serializer_class = DoctorSerializer

    # ordering example: /api/doctors/?ordering=-name
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['name', 'specialization', 'city']

    # create inside atomic transaction
    def perform_create(self, serializer):
        with transaction.atomic():
            serializer.save()

    # update inside atomic transaction
    def perform_update(self, serializer):
        with transaction.atomic():
            serializer.save()
