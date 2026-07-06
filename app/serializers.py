from rest_framework import serializers

from .models import GenericComment


class GenericCommentSerializer(serializers.ModelSerializer):
    owner_id = serializers.IntegerField(source="owner.id", read_only=True)

    class Meta:
        model = GenericComment
        fields = [
            "id",
            "owner_id",
            "name",
            "slug",
            "description",
            "status",
            "metadata",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "owner_id", "created_at", "updated_at"]
