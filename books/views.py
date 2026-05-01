from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm
from .models import Book


@login_required
def dashboard(request):
    books = Book.objects.filter(owner=request.user)
    paginator = Paginator(books, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "books/dashboard.html", {"page_obj": page_obj})


@login_required
def all_books(request):
    books = Book.objects.all().select_related("owner")
    paginator = Paginator(books, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "books/book_list.html", {"page_obj": page_obj})


@login_required
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect("books:dashboard")
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "is_edit": False})


@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("books:dashboard")
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "is_edit": True})


@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == "POST":
        book.delete()
        return redirect("books:dashboard")
    return render(request, "books/book_confirm_delete.html", {"book": book})
