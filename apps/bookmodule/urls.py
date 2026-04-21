from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index),
    path('index2/<int:val1>/', views.index2),
    path('<int:bookId>', views.viewbook),
    path('', views.index, name= "books.index"),
    path('list_books/', views.list_books, name= "books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/links/', views.html5_links, name='html5_links'),
    path('html5/text/formatting/', views.html5_text_formatting, name='html5_text_formatting'),
    path('html5/listing/', views.html5_listing, name='html5_listing'),
    path('html5/tables/', views.html5_tables, name='html5_tables'),
    path('search', views.search_books, name='search_books'),
    path('simple/query', views.simple_query, name='simple_query'),
    path('complex/query', views.lookup_query, name='complex_query'),
    path('lab9_part1/listbooks', views.list_books),
    path('lab9_part1/addbook', views.add_book),
    path('lab9_part1/editbook/<int:id>', views.edit_book),
    path('lab9_part1/deletebook/<int:id>', views.delete_book),
    path('lab9_part2/listbooks', views.list_books_form),
    path('lab9_part2/addbook', views.add_book_form),
    path('lab9_part2/editbook/<int:id>', views.edit_book_form),
    path('lab9_part2/deletebook/<int:id>', views.delete_book_form),
]
