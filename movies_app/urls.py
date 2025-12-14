from django.urls import path
from . import views

urlpatterns = [
path("", views.index, name="index"),
path("movies/", views.movie_list, name="movie_list"),
path("movies/add", views.movie_add, name="movie_add"),
path("movies/<int:pk>/delete", views.movie_delete, name="movie_delete")
]