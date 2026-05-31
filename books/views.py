from django.shortcuts import render
from .models import Book


def book_list(request):
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})


def home(request):
    reading_book = Book.objects.filter(status="reading").first()

    tbr_books = Book.objects.filter(status="tbr")[:5]

    finished_books_count = Book.objects.filter(status="finished").count()

    context = {
        "reading_book": reading_book,
        "tbr_books": tbr_books,
        "finished_books_count": finished_books_count,
    }

    return render(request, "books/home.html", context)
