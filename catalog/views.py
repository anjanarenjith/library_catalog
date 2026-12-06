
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Book
from .forms import BookForm


# Display all books and search books
def book_list(request):

    search = request.GET.get('search', '')
    genre = request.GET.get('genre', '')

    books = Book.objects.all()

    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(isbn__icontains=search)
        )

    if genre:
        books = books.filter(genre=genre)

    paginator = Paginator(books, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    genres = Book.GENRE_CHOICES

    context = {
        'page_obj': page_obj,
        'genres': genres,
        'search': search,
        'selected_genre': genre,
    }

    return render(request, 'catalog/book_list.html', context)


# Add a new book
def book_create(request):

    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')

    else:
        form = BookForm()

    return render(request, 'catalog/book_form.html', {
        'form': form,
        'title': 'Add New Book'
    })


# Display book details
def book_detail(request, pk):

    book = get_object_or_404(Book, pk=pk)

    return render(request, 'catalog/book_detail.html', {
        'book': book
    })


# Edit an existing book
def book_update(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_detail', pk=book.pk)

    else:
        form = BookForm(instance=book)

    return render(request, 'catalog/book_form.html', {
        'form': form,
        'title': 'Edit Book'
    })


# Delete a book
def book_delete(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')

    return render(request, 'catalog/book_confirm_delete.html', {
        'book': book
    })
