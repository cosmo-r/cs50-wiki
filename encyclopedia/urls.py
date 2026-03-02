from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("title/<str:title_name>", views.title, name="title"),
    path("search", views.search, name="search"),
    path("new_page", views.new_page, name="new_page"),
    path("edit/<str:title_name>", views.edit, name="edit"),
    path("random_page", views.random_page, name="random_page"),
]
