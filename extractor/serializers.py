from rest_framework import serializers

ALLOWED_TYPES = ["application/pdf"]
MAX_SIZE_MB = 20


class FileUploadSerializer(serializers.Serializer):
    file = serializers.FileField()

    def validate_file(self, file):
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
