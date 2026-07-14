from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from .models import Menu
from .forms import BookingForm


def home(request):
    featured_items = list(Menu.objects.filter(featured=True)[:3])
    if not featured_items:
        featured_items = Menu.objects.all()[:3]
    return render(request, 'home.html', {'featured_items': featured_items})


def about(request):
    return render(request, 'about.html')


def book(request):
    form = BookingForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_success')
    return render(request, 'book.html', {'form': form})


def book_success(request):
    return render(request, 'book_success.html')


class MenuView(ListView):
    model = Menu
    template_name = 'menu/menu.html'
    context_object_name = 'menu_items'
    ordering = ['name']


def menu_item(request, pk):
    item = get_object_or_404(Menu, pk=pk)
    context = {'item': item}
    return render(request, 'menu/menu_item.html', context)
