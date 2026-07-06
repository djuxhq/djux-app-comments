from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import GenericCommentViewSet


router = DefaultRouter()
router.register("comments", GenericCommentViewSet, basename="comments")

urlpatterns = [
    path("", include(router.urls)),
]
