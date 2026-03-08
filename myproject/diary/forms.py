from django.forms import ModelForm #Pageformクラスの基底クラスであるModelformクラスをインポート
from .models import Page #Pageクラスをインポート

class PageForm(ModelForm): #ModelFormクラスを継承したPageformクラス
    class Meta:
        model = Page
        fields = ["title", "body", "page_date", "picture"] #文字列のとこはユーザーが入力する項目
        
        
    
