from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Book, ReadingStatus
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required




def book_list(request, category_slug= None):
    categories = Category.objects.all()
    books = Book.objects.all()

    category = None
    if category_slug:
        category = get_object_or_404(Category, slug = category_slug)
        books = books.filter(category=category)

    return render(request, 'main/catalog/catalog_list.html',
                  {'categories': categories,
                   'category': category,
                   'books': books})

def book_detail(request, id, slug):
    book = get_object_or_404(Book, id=id, slug=slug, available=True)

    in_library = False
    if request.user.is_authenticated:
        in_library = ReadingStatus.objects.filter(
            user=request.user,
            book=book
        ).exists()

    return render(request, 'main/catalog/book_detail.html', {
        'book': book,
        'in_library': in_library
    })


@login_required
def add_to_library(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if ReadingStatus.objects.filter(user=request.user, book=book).exists():
        messages.info(request, f'Книга "{book.name}" уже есть в вашей библиотеке!')
    else:
        ReadingStatus.objects.create(
            user=request.user,
            book=book,
            status='planned'
        )
        messages.success(request, f'Книга "{book.name}" добавлена в библиотеку!')

    return redirect('main:book_detail', id=book.id, slug=book.slug)


@login_required
def library_list(request):
    # Получаем статусы чтения для текущего пользователя
    statuses = ReadingStatus.objects.filter(user=request.user).select_related('book')

    # Фильтрация по статусу (если передан параметр фильтра)
    status_filter = request.GET.get('status', 'all')
    if status_filter != 'all':
        statuses = statuses.filter(status=status_filter)

    # Группируем книги по статусам
    reading_books = statuses.filter(status='reading')
    planned_books = statuses.filter(status='planned')
    read_books = statuses.filter(status='read')

    # Получаем статистику
    stats = {
        'total': statuses.count(),
        'reading': reading_books.count(),
        'planned': planned_books.count(),
        'read': read_books.count(),
    }

    return render(request, 'main/library/library_list.html', {
        'reading_books': reading_books,
        'planned_books': planned_books,
        'read_books': read_books,
        'stats': stats,
        'current_filter': status_filter,
    })


@login_required
def update_reading_status(request, book_id):
    if request.method == 'POST':
        book = get_object_or_404(Book, id=book_id)
        status = request.POST.get('status')

        reading_status, created = ReadingStatus.objects.get_or_create(
            user=request.user,
            book=book,
            defaults={'status': status}
        )

        if not created:
            reading_status.status = status
            reading_status.save()

        messages.success(request, f'Статус книги "{book.name}" обновлен!')

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True})

        return redirect('main:library_list')

    return redirect('main/library/library_list')


@login_required
def remove_from_library(request, book_id):
    if request.method == 'POST':
        book = get_object_or_404(Book, id=book_id)
        ReadingStatus.objects.filter(user=request.user, book=book).delete()

        messages.success(request, f'Книга "{book.name}" удалена из библиотеки!')

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True})

        return redirect('main:library_list')

    return redirect('main:library_list')