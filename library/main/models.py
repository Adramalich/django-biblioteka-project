from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ("name",)
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('main:book_list_by_category', args=[self.slug])

class Book(models.Model):
    category = models.ForeignKey(Category,related_name='Books', on_delete=models.CASCADE)
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=100, unique=True)
    author = models.CharField(max_length=100, db_index=True)
    image = models.ImageField(upload_to="books/%Y/%m/%d", null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('main:book_detail', args=[self.id, self.slug])


class ReadingStatus(models.Model):
    READING_STATUS_CHOICES = [
        ('reading', 'Читаю'),
        ('planned', 'В планах'),
        ('read', 'Прочитано'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reading_statuses')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reading_statuses')
    status = models.CharField(
        max_length=10,
        choices=READING_STATUS_CHOICES,
        default='planned'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'book')
        ordering = ('-updated_at',)
        verbose_name = "Статус прочтения"
        verbose_name_plural = "Статусы прочтения"

    def __str__(self):
        return f"{self.user.username} - {self.book.name} - {self.get_status_display()}"