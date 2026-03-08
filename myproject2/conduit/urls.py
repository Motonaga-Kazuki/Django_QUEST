from django.urls import path
from . import views


app_name = "conduit"
urlpatterns = [
    path("", views.home, name="Home"),
    path("page/create/", views.create_article, name="create_article"),
    path("page/<uuid:id>/", views.article, name="article"),
    path("page/<uuid:id>/update/", views.article_update, name="article_update"),
    path("page/<uuid:id>/delete/", views.article_delete, name="article_delete"),
]

