from django.urls import path
from .views import ExtractMultiplePDFsView, ExtractPDFView

urlpatterns = [
    path("extract/", ExtractPDFView.as_view(), name="extract-pdf"),
    path("extract/batch/", ExtractMultiplePDFsView.as_view(), name="extract-pdf-batch"),
]
