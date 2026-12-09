from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from generic_permissions.permissions import PermissionViewMixin
from generic_permissions.visibilities import VisibilityViewMixin

from . import models, serializers


class BaseDenyAll(BasePermission):
    def has_permission(self, request, view):
        return False

    def has_object_permission(self, request, view, obj):
        return False


class Dummy1ViewSet(PermissionViewMixin, VisibilityViewMixin, ModelViewSet):
    serializer_class = serializers.TestModel1Serializer
    queryset = models.Model1.objects.all()

    @action(detail=False, methods=["POST"])
    def export(self, request):
        return Response(status=status.HTTP_204_NO_CONTENT)


class Dummy2ViewSet(PermissionViewMixin, VisibilityViewMixin, ModelViewSet):
    serializer_class = serializers.TestModel2Serializer
    queryset = models.Model2.objects.all()


class DummyBaseViewSet(PermissionViewMixin, VisibilityViewMixin, ModelViewSet):
    permission_classes = [BaseDenyAll]
    serializer_class = serializers.TestModel1Serializer
    queryset = models.Model1.objects.all()


class ReadOnlyPKViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ReadOnlyPKSerializer
    queryset = models.Model1.objects.all()


class ReadOnlySourcePKViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ReadOnlySourcePKSerializer
    queryset = models.Model1.objects.all()


class QuerysetViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.QuerysetSerializer
    queryset = models.Model1.objects.all()


class ReadOnlyResourceViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ReadOnlyResourceSerializer
    queryset = models.Model1.objects.all()


class ReadOnlySourceResourceViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ReadOnlySourceResourceSerializer
    queryset = models.Model1.objects.all()


class ReadOnlyIncludedViewSet(VisibilityViewMixin, ReadOnlyModelViewSet):
    serializer_class = serializers.ReadOnlyIncludedSerializer
    queryset = models.Model1.objects.all()
