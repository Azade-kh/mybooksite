
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Book
from .forms import CommentForm

# لیست کتاب‌ها
class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

# جزئیات کتاب
class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.book = self.object
            comment.save()
            messages.success(request, 'نظر شما ثبت شد.')
            return redirect('book_detail', pk=self.object.pk)
        context = self.get_context_data(comment_form=form)
        return self.render_to_response(context)

# افزودن کتاب جدید
class BookCreateView(CreateView):
    model = Book
    template_name = 'books/book_form.html'
    fields = ['title', 'author', 'description', 'cover_image', 'publish_year', 'category']
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        messages.success(self.request, 'کتاب با موفقیت اضافه شد!')
        return super().form_valid(form)

# ویرایش کتاب
class BookUpdateView(UpdateView):
    model = Book
    template_name = 'books/book_form.html'
    fields = ['title', 'author', 'description', 'cover_image', 'publish_year', 'category']
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        messages.success(self.request, 'کتاب با موفقیت ویرایش شد!')
        return super().form_valid(form)

# حذف کتاب
class BookDeleteView(DeleteView):
    model = Book
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'کتاب با موفقیت حذف شد!')
        return super().delete(request, *args, **kwargs)