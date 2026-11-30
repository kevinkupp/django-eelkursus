from django.template import loader
from django.http import HttpResponse
from .models import Book

def books(request):
    template = loader.get_template('books.html')
    context = {
        'books': [
            {'pealkiri': 'Tõde ja õigus I', 'autor': 'A. H. Tammsaare', 'seisund': 'saadaval'},
            {'pealkiri': 'Rehepapp ehk November', 'autor': 'Andrus Kivirähk', 'seisund': 'välja laenutatud'},
            {'pealkiri': 'Väike prints', 'autor': 'Antoine de Saint-Exupéry', 'seisund': 'saadaval'},
            {'pealkiri': 'Harry Potter ja tarkade kivi', 'autor': 'J. K. Rowling', 'seisund': 'välja laenutatud'},
        ]
    }
    return HttpResponse(template.render(context))

def index(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def about(request):
    template = loader.get_template('about.html')
    return HttpResponse(template.render())

def all_books(request):
    mydata = Book.objects.all()
    template = loader.get_template('all_books.html')
    context = {
        'mybooks': mydata,
    }
    return HttpResponse(template.render(context, request))


def available_books(request):
    mydata = Book.objects.filter(staatus=True)
    template = loader.get_template('available_books.html')
    context = {
        'mybooks': mydata,
    }
    return HttpResponse(template.render(context, request))

def specific_author_books(request):
    mydata = Book.objects.filter(autor='A. H. Tammsaare')
    template = loader.get_template('specific_author_books.html')
    context = {
        'mybooks': mydata,
    }
    return HttpResponse(template.render(context, request))
