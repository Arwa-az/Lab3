from django.shortcuts import render
from django.http import HttpResponse
from .models import Publisher, Author, Book
from .models import Student
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from django.db.models.functions import Coalesce
from django.shortcuts import redirect

def index(request): 
    name = request.GET.get("name") or "world!" # add this line
    return render(request, "bookmodule/index.html", {"name": name})


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def viewbook(request, bookId):
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J. Humble and D. Farley'}
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'}

    targetBook = None

    if book1['id'] == bookId:
        targetBook = book1
    if book2['id'] == bookId:
        targetBook = book2

    context = {'book': targetBook}
    return render(request, 'bookmodule/show.html', context)

def index(request):
    return render(request, "bookmodule/index.html")
# def list_books(request):
#     return render(request, 'bookmodule/list_books.html')
def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')

def html5_links(request):
    return render(request, 'html5/links.html')

def html5_text_formatting(request):
    return render(request, 'html5/text_formatting.html')

def html5_listing(request):
    return render(request, 'html5/listing.html')

def html5_tables(request):
    return render(request, 'html5/tables.html')

def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): 
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True
            if contained: 
                newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books':newBooks})
    return render(request, 'bookmodule/search.html')


def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E.Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'AndriyBurkov'}
    return [book1, book2, book3]


def simple_query(request):
    mybooks=Book.objects.filter(title__icontains='and')
    mybooks=Book.objects.filter(author__icontains='and')
    # mybooks=Book.objects.all()
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def lookup_query(request):
    mybooks=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')
    
# def task1(request):
#     books = Book.objects.filter(Q(price__lte=80))
#     books = Book.objects.filter(Q(price__gte=80))
#     return render(request, 'bookmodule/task1.html', {'books':books})

# def task2(request):
#     books = Book.objects.filter(
#         Q(quantity__gte=3) &
#         (Q(title__icontains='co') | Q(authors__icontains='co'))
#     )
#     return render(request, 'bookmodule/task2.html', {'books':books})

# def task3(request):
#     books = Book.objects.filter(
#         Q(edition__lt=3) &
#         ~(Q(title__icontains='co') | Q(authors__icontains='co'))
#     )
#     return render(request, 'bookmodule/task3.html', {'books':books})

# def task4(request):
#     books = Book.objects.all().order_by('title')
#     return render(request, 'bookmodule/task4.html', {'books':books})

# def task5(request):
#     stats = Book.objects.aggregate(
#         count = Count('id'),
#         total = Sum('price'),
#         avg = Avg('price'),
#         max = Max('price'),
#         min = Min('price')
#     )
#     return render(request, 'bookmodule/task5.html', {'stats':stats})

# def task7(request):
#     data = Student.objects.values('address__city').annotate(count=Count('id'))
#     return render(request, 'bookmodule/task7.html', {'data': data})



def task1(request):
    total_books = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0

    books = Book.objects.all()

    for book in books:
        if total_books > 0:
            book.percentage = (book.quantity / total_books) * 100
        else:
            book.percentage = 0

    return render(request, 'bookmodule/task1.html', {'books': books})


def task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(request, 'bookmodule/task2.html', {'publishers': publishers})


def task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book_date=Min('book__pubdate')
    )

    return render(request, 'bookmodule/task3.html', {'publishers': publishers})

def task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/task4.html', {'publishers': publishers})

def task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count(
            'book',
            filter=Q(book__rating__gte=4)
        )
    )

    return render(request, 'bookmodule/task5.html', {'publishers': publishers})

def task6(request):
    publishers = Publisher.objects.annotate(
        filtered_count=Count(
            'book',
            filter=Q(book__price__gt=50) &
                   Q(book__quantity__lt=5) &
                   Q(book__quantity__gt=1)
        )
    )

    return render(request, 'bookmodule/task6.html', {'publishers': publishers})



def list_books(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/list_books.html', {'books': books})

def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')

        Book.objects.create(title=title, author=author)

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/add_book.html')

def edit_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.save()

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/edit_book.html', {'book': book})

def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part1/listbooks')