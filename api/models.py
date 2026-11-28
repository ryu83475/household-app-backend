from django.db import models
from django.contrib.auth.models import User
import uuid

"""
家計簿アプリのデータベースモデル定義

- 収入・支出・残高の管理
- UUIDによる取引データの識別
- ユーザーと取引データの紐付け
- 金額・カテゴリ・内容・取引日の管理
- 作成日時・更新日時の自動記録
"""


# Create your models here.
class Transaction(models.Model):
    TYPE_CHOICES = [
        ("income", "収入"),
        ("expense", "支出"),
        ("balance", "残高"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=0)
    category = models.CharField(max_length=20)
    content = models.CharField(max_length=50)
    date = models.DateField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
