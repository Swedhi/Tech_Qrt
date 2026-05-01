from django.urls import path

from . import views

app_name = "books"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("books/", views.all_books, name="book_list"),
    path("books/add/", views.book_create, name="book_add"),
    path("books/<int:pk>/edit/", views.book_update, name="book_edit"),
    path("books/<int:pk>/delete/", views.book_delete, name="book_delete"),
]
