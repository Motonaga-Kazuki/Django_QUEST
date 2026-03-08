from django.db import models
from django.conf import settings
import uuid

class ArticlePage(models.Model): #記事の中身の情報
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, verbose_name="ID")
    title = models.CharField(max_length=100, verbose_name="タイトル")
    description = models.TextField(max_length=1000, verbose_name="概要")
    body = models.TextField(verbose_name="本文")
    #page_date = models.DateField(verbose_name="日付")
    tags = models.ManyToManyField('Tag', related_name='articles', verbose_name="タグ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="作成日時")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新日時")
    
    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

