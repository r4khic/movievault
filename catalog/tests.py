from django.test import TestCase
from django.urls import reverse
from .models import Movie


class MovieListViewTest(TestCase):
    def setUp(self):
        Movie.objects.create(title="Inception", director="Nolan", year=2010)
        Movie.objects.create(title="Parasite", director="Bong Joon-ho", year=2019)

    def test_list_returns_200(self):
        response = self.client.get("/movies/")
        self.assertEqual(response.status_code, 200)

    def test_list_shows_all_movies(self):
        response = self.client.get("/movies/")
        content = response.content.decode()
        self.assertIn("Inception", content)
        self.assertIn("Parasite", content)

    def test_detail_404_for_missing_movie(self):
        response = self.client.get("/movies/999/")
        self.assertEqual(response.status_code, 404)