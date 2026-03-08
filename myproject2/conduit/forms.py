from django import forms
from django.forms import ModelForm
from .models import ArticlePage
from .models import Tag

#class ArticlePageForm(ModelForm):
#    class Meta:
#        model = ArticlePage
#        fields = ["title", "description", "body", "tags"]

class ArticlePageForm(ModelForm):
    # 画面表示用の「テキスト入力欄」を自分で定義する
    # これがHTMLの <input name="tags"> になる
    tags_input = forms.CharField(
        required=False, 
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter tags'})
    )

    class Meta:
        model = ArticlePage
        fields = ["title", "description", "body"] 

    def save(self, commit=True):
        #記事本体を保存
        article = super().save(commit=False)
        if commit:
            article.save()

        #tags_input から文字列を取り出して、Tagモデルを作成・紐付け
        tag_data = self.cleaned_data.get('tags_input', '')
        tag_list = [t.strip() for t in tag_data.split(',') if t.strip()]

        if commit:
            article.tags.clear()
            for tag_name in tag_list:
                tag, _ = Tag.objects.get_or_create(name=tag_name)
                article.tags.add(tag)
        
        return article        