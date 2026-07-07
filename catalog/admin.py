from django.contrib import admin
from .models import Movie, Review


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "director", "year")
    list_filter = ("year", "director")
    search_fields = ("title", "director")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("author", "movie", "rating")
    list_filter = ("rating",)

admin.site.site_header = "MovieVault Admin"
admin.site.site_title = "MovieVault"