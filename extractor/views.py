from dataclasses import asdict

from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import FileUploadSerializer
from .services import extract_pdf


class ExtractPDFView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request: Request) -> Response:
        serializer = FileUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"success": False, "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        uploaded_file = serializer.validated_data["file"]

        try:
            result = extract_pdf(uploaded_file, filename=uploaded_file.name)
        except Exception as exc:
            return Response(
                {"success": False, "errors": {"file": [str(exc)]}},
                status=status.HTTP_422_UNPROCESSABLE_ENTITY,
            )

        return Response(
            {
                "success": True,
                "data": asdict(result),
            },
            status=status.HTTP_200_OK,
        )
