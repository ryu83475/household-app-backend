from django.urls import path
from django.urls import include
from rest_framework import routers
from api.views import (
    TransactionViewSet,
    UserViewSet,
    ManageUserView,
)

router = routers.DefaultRouter()
router.register("users", UserViewSet, basename="user")
router.register("transactions", TransactionViewSet, basename="transaction")
# パスとビューの紐付け
urlpatterns = [
    path("myself/", ManageUserView.as_view(), name="myself"),
    path("", include(router.urls)),
]
