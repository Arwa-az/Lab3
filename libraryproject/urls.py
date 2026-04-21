"""
URL configuration for libraryproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from apps.bookmodule import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include("apps.bookmodule.urls")),
    path('users/', include("apps.usermodule.urls")),
    # path('books/lab8/task1', views.task1),
    # path('books/lab8/task2', views.task2),
    # path('books/lab8/task3', views.task3),
    # path('books/lab8/task4', views.task4),
    # path('books/lab8/task5', views.task5),
    # path('books/lab8/task7', views.task7),
    path('books/lab9/task1', views.task1),
    path('books/lab9/task2', views.task2),
    path('books/lab9/task3', views.task3),
    path('books/lab9/task4', views.task4),
    path('books/lab9/task5', views.task5),
    path('books/lab9/task6', views.task6),
    path('books/lab9_part1/listbooks', views.list_books),
    path('books/lab9_part1/addbook', views.add_book),
    path('books/lab9_part1/editbook/<int:id>', views.edit_book),
    path('books/lab9_part1/deletebook/<int:id>', views.delete_book),
    
]
