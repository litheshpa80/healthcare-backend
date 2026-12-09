from django.urls import path
from .views import MappingViewSet

urlpatterns = [
    path("", MappingViewSet.as_view({"get": "list", "post": "create"}), name="mapping-list"),
    path(
        "<int:id>/",
        MappingViewSet.as_view({"get": "list_by_patient", "delete": "destroy"}),
        name="mapping-detail-or-patient-list",
    ),
]
