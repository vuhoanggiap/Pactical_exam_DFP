from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Book

MAX_PRICE = Decimal('99999999.99')


@ensure_csrf_cookie
def book_list(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip()
        price_raw = request.POST.get('price')
        if not title or not author or not price_raw:
            return redirect('book_list')
        try:
            price = Decimal(price_raw).quantize(Decimal('0.01'))
        except (InvalidOperation, TypeError):
            return redirect('book_list')
        if price < 0 or price > MAX_PRICE:
            return redirect('book_list')
        Book.objects.create(title=title, author=author, price=price)
        return redirect('book_list')

    books = Book.objects.all()
    expensive_books = Book.objects.filter(price__gt=100)
    total_count = books.count()

    return render(request, 'books/book_list.html', {
        'books': books,
        'expensive_books': expensive_books,
        'total_count': total_count,
    })


@login_required
def dashboard(request):
    return render(request, 'books/dashboard.html')


def logout_user(request):
    logout(request)
    return redirect('login')
