from rest_framework.routers import SimpleRouter

from . import views

r = SimpleRouter()

r.register(r"test1", views.Dummy1ViewSet)
r.register(r"test2", views.Dummy2ViewSet)
r.register(r"read-only-pk", views.ReadOnlyPKViewSet, basename="read-only-pk")
r.register(
    r"read-only-source-pk",
    views.ReadOnlySourcePKViewSet,
    basename="read-only-source-pk",
)
r.register(r"queryset", views.QuerysetViewSet, basename="queryset")
r.register(
    r"read-only-resource", views.ReadOnlyResourceViewSet, basename="read-only-resource"
)
r.register(
    r"read-only-source-resource",
    views.ReadOnlySourceResourceViewSet,
    basename="read-only-source-resource",
)
r.register(
    r"read-only-included", views.ReadOnlyIncludedViewSet, basename="read-only-included"
)

urlpatterns = r.urls
