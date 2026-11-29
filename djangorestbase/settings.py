"""
Django REST Framework バックエンド設定

- 環境変数・秘密鍵の管理
- デバッグモード・許可ホストの設定
- アプリケーション・ミドルウェアの設定
- CORS・URLルーティングの設定
- データベース設定（SQLite）
- パスワードバリデーション
- 言語・タイムゾーンの設定
- 静的ファイルの設定
- 本番環境のセキュリティ設定（HTTPS・HSTS・Cookie）
- APIのリクエスト回数制限（Throttling）
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env.local")

# Djangoの秘密鍵
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

# デバッグモード（未設定の場合はFalse）
DEBUG = os.getenv("DJANGO_DEBUG", "False").lower() == "true"

# アクセスを許可するホスト名・IPアドレス
ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
    if host.strip()
]

# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework.authtoken",
    "api.apps.ApiConfig",
    "corsheaders",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# クロスオリジン通信を許可するフロントエンドのURL
CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv("DJANGO_CORS_ALLOWED_ORIGINS", "").split(",")
    if origin.strip()
]

ROOT_URLCONF = "djangorestbase.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "djangorestbase.wsgi.application"


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = "ja"

TIME_ZONE = "Asia/Tokyo"

USE_I18N = True

USE_TZ = True

# 静的ファイルの公開URL
STATIC_URL = "/static/"

# collectstaticで静的ファイルを収集するディレクトリ
STATIC_ROOT = BASE_DIR / "staticfiles"

# 本番環境のセキュリティ設定
if not DEBUG:
    # HSTSを有効化（最初は60秒間）
    SECURE_HSTS_SECONDS = 60

    # Nginxから転送されたHTTPS通信を認識する
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

    # HTTPからHTTPSへのリダイレクト
    SECURE_SSL_REDIRECT = True

    # CookieをHTTPS通信に限定する
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

# Django REST Frameworkの設定
REST_FRAMEWORK = {
    # APIのリクエスト回数制限
    "DEFAULT_THROTTLE_RATES": {
        # api/views.pyのLoginView（ObtainAuthTokenを継承）に適用
        # throttle_scope = "login" と対応
        "login": "5/min",
    },
    # NginxからX-Forwarded-Forというカンマ区切りのIPアドレス(文字列)が送られる
    # X-Forwarded-Forから、プロキシサーバーの数に応じてクライアントのIPアドレスを取得する
    # 取得したIPアドレスをもとに、APIのリクエスト回数を制限する
    # 開発環境：0（REMOTE_ADDRから直接取得）
    # 本番環境：1（X-Forwarded-Forの右から1番目を取得）
    "NUM_PROXIES": 0 if DEBUG else 1,
}
