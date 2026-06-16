from rest_framework import serializers

ALLOWED_TYPES = ["application/pdf"]
MAX_SIZE_MB = 20


def validate_pdf_file(file):
    content_type = getattr(file, "content_type", "")
    if content_type not in ALLOWED_TYPES:
        raise serializers.ValidationError(
            f"Unsupported file type '{content_type}'. Only PDF is accepted."
        )
    if file.size > MAX_SIZE_MB * 1024 * 1024:
        raise serializers.ValidationError(
            f"File size exceeds the {MAX_SIZE_MB} MB limit."
        )
    return file


class FileUploadSerializer(serializers.Serializer):
    file = serializers.FileField()

    def validate_file(self, file):
        return validate_pdf_file(file)


class MultiFileUploadSerializer(serializers.Serializer):
    files = serializers.ListField(
        child=serializers.FileField(), allow_empty=False
    )

    def validate_files(self, files):
        for file in files:
            validate_pdf_file(file)
        return files
