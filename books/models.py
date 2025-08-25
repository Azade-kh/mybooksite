from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته")
    
    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان کتاب")
    author = models.CharField(max_length=100, verbose_name="نویسنده")
    description = models.TextField(verbose_name="توضیحات", blank=True)
    cover_image = models.ImageField(upload_to='book_covers/', null=True, blank=True)
    publish_year = models.PositiveIntegerField(verbose_name="سال انتشار", null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, verbose_name="نام کاربر")
    text = models.TextField(verbose_name="متن نظر")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.book.title}"
