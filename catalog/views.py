from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404
from rest_framework import status, generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from catalog.models import Movie, Review
from catalog.serializers import MovieSerializer


def home(request):
    return HttpResponse("Welcome to the home page")

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    text = f"<h2>{movie.title} ({movie.year})</h2>"
    for r in movie.reviews.all():
        text += f"{r.author.username}: {r.text} — {r.rating}/10<br>"
    return HttpResponse(text)

def movie_list(request):
    movies = Movie.objects.all()
    lines = [f"{m.title} ({m.year}) — реж. {m.director}" for m in movies]
    return HttpResponse("<br>".join(lines))

def movie_list_json(request):
    movies = Movie.objects.all()
    data = [
        {"id": m.id, "title": m.title, "director": m.director, "year": m.year}
        for m in movies
    ]
    return JsonResponse({"movies": data})

def movies_by_director(request, director_name):
    movies = Movie.objects.filter(director=director_name)
    if not movies:
        return HttpResponse(f"Фильмов режиссёра {director_name} не найдено")
    lines = [f"{m.title} ({m.year})" for m in movies]
    return HttpResponse("<br>".join(lines))

@login_required
def add_review(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    text = request.GET.get("text", "")
    rating = request.GET.get("rating", 5)

    review = Review.objects.create(
        movie=movie,
        author=request.user,
        text=text,
        rating=rating,
    )
    return HttpResponse(f"Отзыв от {review.author.username} добавлен")


@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    if review.author != request.user:
        return HttpResponseForbidden("Это не ваш отзыв — удалять нельзя")

    review.delete()
    return HttpResponse("Отзыв удалён")



@api_view(["GET", "POST"])
def movie_list_api(request):
    if request.method == "GET":
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    serializer = MovieSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MovieListCreate(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


class MovieRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer