
from django.db import models
from django.core.exceptions import ValidationError
from datetime import date


class Book(models.Model):

    GENRE_CHOICES = [
        ('Fiction', 'Fiction'),
        ('Non-fiction', 'Non-fiction'),
        ('Science', 'Science'),
        ('History', 'History'),
        ('Technology', 'Technology'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=13, unique=True)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    published_year = models.PositiveIntegerField()
    number_of_copies = models.PositiveIntegerField(default=1)
    is_available = models.BooleanField(default=True)
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.isbn:
            if not self.isbn.isdigit() or len(self.isbn) not in [10, 13]:
                raise ValidationError({
                    'isbn': 'ISBN must contain exactly 10 or 13 digits.'
                })

        current_year = date.today().year

        if self.published_year < 1450 or self.published_year > current_year:
            raise ValidationError({
                'published_year': 'Enter a valid published year.'
            })

        if self.number_of_copies < 1:
            raise ValidationError({
                'number_of_copies': 'Number of copies must be at least 1.'
            })

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']

