from rest_framework import serializers
from rest_framework_json_api import serializers as json_api_serializers

from generic_permissions.validation import ValidatorMixin
from generic_permissions.visibilities import (
    VisibilityPrimaryKeyRelatedField,
    VisibilityResourceRelatedField,
    VisibilitySerializerMixin,
)

from . import models


class TestModel1Serializer(
    ValidatorMixin, VisibilitySerializerMixin, serializers.ModelSerializer
):
    serializer_related_field = VisibilityPrimaryKeyRelatedField
    explicit = VisibilityPrimaryKeyRelatedField(
        queryset=models.Model1.objects.all(), many=True, source="many"
    )

    class Meta:
        model = models.Model1
        fields = "__all__"


class TestModel2Serializer(ValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = models.Model2
        fields = "__all__"


class ReadOnlyPKSerializer(VisibilitySerializerMixin, serializers.ModelSerializer):
    # The pk only optimization always applies
    model2 = VisibilityPrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = models.Model1
        fields = ["id", "model2"]


class QuerysetSerializer(VisibilitySerializerMixin, serializers.ModelSerializer):
    model2 = VisibilityPrimaryKeyRelatedField(queryset=models.Model2.objects.all())

    class Meta:
        model = models.Model1
        fields = ["id", "model2"]


class JSONAPIModel2Serializer(json_api_serializers.ModelSerializer):
    class Meta:
        model = models.Model2
        fields = ["text"]


class ReadOnlyResourceSerializer(
    VisibilitySerializerMixin, json_api_serializers.ModelSerializer
):
    # Without an included serializer, the related object is loaded
    model2 = VisibilityResourceRelatedField(read_only=True)

    class Meta:
        model = models.Model1
        fields = ["id", "model2"]


class ReadOnlyIncludedSerializer(ReadOnlyResourceSerializer):
    # With an included serializer, the pk only optimization applies
    included_serializers = {"model2": JSONAPIModel2Serializer}
