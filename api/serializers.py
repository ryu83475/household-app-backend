from rest_framework import serializers
from .models import Transaction
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "password")
        extra_kwargs = {"password": {"write_only": True, "required": True}}

    def create(self, validated_data):
        # create_user()は自動でパスワードをハッシュ化して保存する
        user = User.objects.create_user(**validated_data)
        Token.objects.create(user=user)
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)

        user = super().update(instance, validated_data)

        if password is not None:
            user.set_password(password)
            user.save()

        return user

    def validate(self, attrs):
        # 登録予定のユーザー情報を作成（DBには保存しない）
        user = User(username=attrs["username"])

        # settings.pyで定義されたパスワードバリデーターを実行
        try:
            validate_password(attrs["password"], user=user)
        except ValidationError as e:
            raise serializers.ValidationError({"password": e.messages})

        return attrs


class TransactionSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M", read_only=True)
    updated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M", read_only=True)
    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=0,
        coerce_to_string=False,
    )

    class Meta:
        model = Transaction
        fields = [
            "id",
            "user",
            "amount",
            "category",
            "content",
            "date",
            "type",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user"]
