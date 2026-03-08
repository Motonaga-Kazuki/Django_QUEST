from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from .forms import PageForm
from .models import Page
from datetime import datetime
from zoneinfo import ZoneInfo


class IndexView(LoginRequiredMixin,View):
    def get(self, request):  #getメソッド
        datetime_now = datetime.now(
            ZoneInfo("Asia/Tokyo")
        ).strftime("%Y年%m月%d日 %H:%M:%S")
        return render(
            request, "diary/index.html", {"datetime_now": datetime_now})
        
class PageCreateView(LoginRequiredMixin,View):
    def get(self, request): #getメソッド,データを入力する画面を表示する
        form = PageForm()
        return render(request, "diary/page_form.html", {"form": form})
    #第三引数の辞書は、PageFormで定義した入力項目をHTML側へ渡す役割
    #{{ form.as_p }}と書いたところに入力項目が自動で生成される
    
    def post(self, request): #postメソッド、ユーザーが保存ボタンを押したときに動く
        form = PageForm(request.POST, request.FILES) #ユーザーが入力したデータを持つformクラスのオブジェクト
        if form.is_valid():           #入力項目のバリデーション(値のチェック)
            form.save()               #ORM(オーアールマッパー)でSQL文を書かなくてもデータベースを操作
            return redirect("diary:index")#アプリ名:パスの名前で、リダイレクト先を指定、indexはurls.pyにある
        return render(request, "diary/page_form.html", {"form": form})
    
class PagelistView(LoginRequiredMixin,View):
    def get(self, request):
        page_list = Page.objects.order_by("-page_date") #データベースから日記ページのデータをすべて取得
        return render(request, "diary/page_list.html", {"page_list": page_list})
        

class PageDetailView(LoginRequiredMixin,View):
    def get(self, request, id): #idはパラメータとして送られてくる日記のページのid
        page = get_object_or_404(Page, id=id) #データベースから、IDが一致するPageのデータを取得
        return render(request, "diary/page_detail.html", {"page": page})  
    
class PageUpdateView(LoginRequiredMixin,View):
    def get(self, request, id):
        page = get_object_or_404(Page, id=id) #データベースから、IDが一致するPageのデータを取得
        form = PageForm(instance=page) #登録されていたデータをFormに含める
        return render(request, "diary/page_update.html", {"form": form})
    
    def post(self, request, id):
        page = get_object_or_404(Page, id=id)
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            return redirect("diary:page_detail", id=id)
        return render(request, "diary/page_update.html", {"form": form})
    
class PageDeleteView(LoginRequiredMixin,View):
    def get(self, request, id):
        page = get_object_or_404(Page, id=id)
        return render(request, "diary/page_confirm_delete.html", {"page": page})
    def post(self, request, id):
        page = get_object_or_404(Page, id=id)
        page.delete()
        return redirect('diary:page_list')
        
    
    
index = IndexView.as_view()
page_create = PageCreateView.as_view()
page_list = PagelistView.as_view()
page_detail = PageDetailView.as_view()
page_update = PageUpdateView.as_view()
page_delete = PageDeleteView.as_view()

