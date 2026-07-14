from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('book/success/', views.book_success, name='book_success'),
    path('menu/', views.MenuView.as_view(), name='menu'),
    path('menu_item/<int:pk>/', views.menu_item, name='menu_item'),
]
