from django.urls import path

from . import views

app_name = "library"

urlpatterns = [
    path("", views.home, name="home"),
    path("catalog/", views.catalog, name="catalog"),
    path("search/", views.search, name="search"),
    path("my-books/", views.my_books, name="my_books"),
    path("contacts/", views.contacts, name="contacts"),
    path("books/<slug:slug>/", views.book_detail, name="book_detail"),
]
