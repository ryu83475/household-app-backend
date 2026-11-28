from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import generics
from rest_framework import mixins
from .models import Transaction
from rest_framework import (
    viewsets,
)  # viewsets.ModelViewSetで,一覧,詳細,作成,更新,削除を自動生成できる
from .serializers import (
    TransactionSerializer,
    UserSerializer,
)


# mixins.CreateModelMixinでクリエイトのみにできる
class UserViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = UserSerializer
    permission_classes = (AllowAny,)


# ユーザーの認証と権限
class ManageUserView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    authentication_classes = (
        TokenAuthentication,
    )  # トークンの'認証'のある人だけが見れる
    permission_classes = (IsAuthenticated,)  # ログインしている人だけが見る'権限'をもつ

    def get_object(self):
        return self.request.user  # getメソッドでログインしているユーザーを返す


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    authentication_classes = (TokenAuthentication,)  # 認証
    permission_classes = (IsAuthenticated,)  # 権限 APIのアクセス権限を持っているか

    def get_queryset(self):
        return Transaction.objects.filter(
            user=self.request.user,
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
