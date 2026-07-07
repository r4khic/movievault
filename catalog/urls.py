from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("movies/", views.movie_list, name="movie_list"),
    path("movies/<int:movie_id>/", views.movie_detail, name="movie_detail"),
    path("directors/<str:director_name>/", views.movies_by_director, name="movies_by_director"),
    path("api/movies/", views.movie_list_json, name="movie_list_json"),
    path("movies/<int:movie_id>/review/", views.add_review, name="add_review"),
    path("reviews/<int:review_id>/delete/", views.delete_review, name="delete_review"),
    path("api/v2/movies/", views.movie_list_api, name="movie_list_api"),
    path("api/v3/movies/", views.MovieListCreate.as_view(), name="movie_list_create"),
    path("api/v3/movies/<int:pk>/", views.MovieRetrieveUpdateDestroy.as_view(), name="movie_rud"),

]
