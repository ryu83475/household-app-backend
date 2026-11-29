"""
Django REST Framework URLルーティング設定

- /admin/ : Django管理画面
- /api/   : api/urls.pyで定義された各APIへのルーティング
- /auth/  : ログイン・認証トークンの取得（リクエスト回数制限あり）
"""

from django.contrib import admin
from django.urls import path
from django.urls import include
from api.views import LoginView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
    path("auth/", LoginView.as_view()),
]
