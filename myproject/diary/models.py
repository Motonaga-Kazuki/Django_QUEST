from django.db import models
from pathlib import Path
import uuid #高確率で被りを起こさない識別子を生成する

class Page(models.Model): #日記のページのクラス、modelsのModelクラスを継承
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,
                          editable=False, verbose_name="ID") #primary_keyは日記のページを一意に識別するためのカラム
    title = models.CharField(max_length=100, verbose_name="タイトル")
    body = models.TextField(max_length=2000, verbose_name="本文")
    page_date = models.DateField(verbose_name="日付")
    picture = models.ImageField(
        upload_to = "diary/picture/", blank=True, null=True, verbose_name="写真")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="作成日時")#auto_now_addはそのデータが初めて作成された日時を保存する
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新日時") #データが保存更新されるとその日時を保存
    
    def __str__(self):
        return self.title
    
    def delete(self, *args, **kwargs):
        picture = self.picture
        super().delete(*args, **kwargs) #基底クラスのdeleteを呼び出す
        if picture:
            Path(picture.path).unlink(missing_ok=True)

