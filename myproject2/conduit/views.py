from django.shortcuts import render, redirect, get_object_or_404                 #renderは画面のレスポンスを返す
from django.views import View                                                    #汎用的なViewの基底クラス
from .models import ArticlePage, Tag
from .forms import ArticlePageForm

class HomeView(View):
    def get(self, request):
        article_list = ArticlePage.objects.all()
        return render(request, "conduit/Home.html", {"article_list": article_list}) 
                    #(request, (返す画面のHTMLファイル), {"渡されるHTMLの名前":渡すデータ})
                    
    def home_view(request):
        context = {
        'article_list': ArticlePage.objects.all().order_by('-created_at'),
        'tags': Tag.objects.all()  # サイドバー用に全てのタグを取得
    }
        return render(request, "conduit/home.html", context)
    
class CreateAtrticleView(View):
    def get(self, request):
        form = ArticlePageForm()
        return render(request, "conduit/Create_Edit_Article.html")
    
    def post(self, request): #publish Articleを押したときに動く
        form = ArticlePageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("conduit:Home")
        return render(request, "conduit/Create_Edit_Article.html")
    
class ArticleView(View):
    def get(self, request, id):
        article_page = get_object_or_404(ArticlePage, id=id)
        return render(request, "conduit/Article.html", {"article_page": article_page})
    
class ArticleUpdateView(View):
    def get(self, request, id):
        article_page = get_object_or_404(ArticlePage, id=id)
        form = ArticlePageForm(instance=article_page)
        return render(request, "conduit/Article_update.html", {"form": form})
    
    def post(self, request, id):
        article_page = get_object_or_404(ArticlePage, id=id)
        form = ArticlePageForm(request.POST, request.FILES, instance=article_page)
        if form.is_valid():
            form.save()
            return redirect("conduit:article", id=id)
        #エラーがある場合は form を渡して再表示
        return render(request, "conduit/Article_update.html", {"form": form})
    
class ArticleDeleteView(View):
    def get(self, request, id):
        article_page = get_object_or_404(ArticlePage, id=id)
        return render(request, "conduit/Article_confirm_delete.html", {"article_page": article_page})
    
    def post(self, request, id):
        article_page = get_object_or_404(ArticlePage, id=id)
        article_page.delete()
        return redirect("conduit:Home")
        
    
    

home = HomeView.as_view()                           #関数に変換
create_article = CreateAtrticleView.as_view()
article = ArticleView.as_view()
article_update = ArticleUpdateView.as_view()
article_delete = ArticleDeleteView.as_view()

