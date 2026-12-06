
from django import forms
from datetime import date
from .models import Book


class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            'title',
            'author',
            'isbn',
            'genre',
            'published_year',
            'number_of_copies',
            'is_available',
            'description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter book title'
            }),

            'author': forms.TextInput(attrs={
                'placeholder': 'Enter author name'
            }),

            'isbn': forms.TextInput(attrs={
                'placeholder': 'Enter ISBN'
            }),

            'published_year': forms.NumberInput(),

            'number_of_copies': forms.NumberInput(attrs={
                'min': 1
            }),

            'description': forms.Textarea(attrs={
                'rows': 5
            }),
        }

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn'].strip()

        if not isbn.isdigit() or len(isbn) not in [10, 13]:
            raise forms.ValidationError(
                'ISBN must contain exactly 10 or 13 digits.'
            )

        return isbn

    def clean_published_year(self):
        year = self.cleaned_data['published_year']
        current_year = date.today().year

        if year < 1450 or year > current_year:
            raise forms.ValidationError(
                f'Enter a valid year between 1450 and {current_year}.'
            )

        return year

    def clean_number_of_copies(self):
        copies = self.cleaned_data['number_of_copies']

        if copies < 1:
            raise forms.ValidationError(
                'Number of copies must be at least 1.'
            )

        return copies
