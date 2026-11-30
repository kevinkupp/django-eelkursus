from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.books, name='books'),
    path('about/', views.about, name='about'),
    path('', views.index, name='index'),
    path('all_books/', views.all_books, name='all_books'),
    path('available/', views.available_books, name='available_books'),
    path('specific_author_books/', views.specific_author_books, name='author_books'),
]
