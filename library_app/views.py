from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponse
from .models import Book, Author
from .serializers import BookSerializer
from .fields import BookAgeField


# CBVs for Books
class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        queryset = super().get_queryset()
        author_name = self.request.GET.get('author')
        if author_name:
            queryset = queryset.filter(author__name__icontains=author_name)
        return queryset

class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'

class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'published_year']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        serializer = BookSerializer(data=form.cleaned_data)
        if serializer.is_valid():
            return super().form_valid(form)
        return self.form_invalid(form)

class BookUpdateView(UpdateView):
    model = Book
    fields = ['title', 'author', 'published_year']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        serializer = BookSerializer(data=form.cleaned_data)
        if serializer.is_valid():
            return super().form_valid(form)
        return self.form_invalid(form)

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'book_confirm_delete.html'
    success_url = reverse_lazy('book_list')

# FBVs for Authors
def author_list(request):
    authors = Author.objects.all()
    return render(request, 'author_list.html', {'authors': authors})

def author_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        Author.objects.create(name=name, bio=bio)
        return redirect('author_list')
    return render(request, 'author_form.html')