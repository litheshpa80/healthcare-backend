from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotFound, PermissionDenied
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer
from patients.models import Patient

class MappingViewSet(viewsets.ModelViewSet):
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post", "delete", "head", "options"]
    lookup_url_kwarg = "id"

    def get_queryset(self):
        queryset = PatientDoctorMapping.objects.select_related(
            "patient", "doctor", "assigned_by"
        ).filter(patient__user=self.request.user)
        if getattr(self, "action", None) == "list_by_patient":
            queryset = queryset.filter(patient_id=self.kwargs.get("id"))
        return queryset

    def list_by_patient(self, request, *args, **kwargs):
        if not Patient.objects.filter(pk=self.kwargs.get("id"), user=request.user).exists():
            raise NotFound("Patient not found.")
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            return self.get_paginated_response(self.get_serializer(page, many=True).data)
        return Response(self.get_serializer(queryset, many=True).data)

    def perform_create(self, serializer):
        serializer.save(assigned_by=self.request.user)

    def perform_destroy(self, instance):
        if instance.patient.user_id != self.request.user.id:
            raise PermissionDenied("You can only remove assignments for your own patients.")
        instance.delete()
