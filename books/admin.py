from django.contrib import admin
from .models import Book, Category, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publish_year', 'category')
    list_filter = ('category',)
    search_fields = ('title', 'author')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'book', 'created_at')
    search_fields = ('name', 'text')
    list_filter = ('created_at',)

