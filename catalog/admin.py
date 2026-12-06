
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'isbn',
        'genre',
        'published_year',
        'number_of_copies',
        'is_available',
    )

    list_filter = ('genre', 'is_available')

    search_fields = ('title', 'author', 'isbn')

