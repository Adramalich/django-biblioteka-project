from django.contrib import admin
from .models import Category, Book, ReadingStatus, CustomUser, CustomUserManager


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'author', 'description', 'created_at', 'updated_at']
    list_filter = ['available', 'created_at', 'updated_at']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(ReadingStatus)
class ReadingStatusAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at', 'updated_at')

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'is_staff', 'is_active']
    list_filter = ['is_staff', 'is_active']
    ordering = ('username',)
    search_fields = ['username', 'email']