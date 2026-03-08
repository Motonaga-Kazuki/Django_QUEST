from django.contrib import admin
from .models import Page

@admin.register(Page)
class PageAdmin(admin.ModelAdmin): #モデル名Adminで命名
    readonly_fields = ["id", "created_at", "updated_at"] #読み取り専用のフィールドとして設定
    

#myprojectにいるとき、python manage.py createsuperuserでログインするユーザーを作成
#リンクの後ろにadminを入れてログイン
