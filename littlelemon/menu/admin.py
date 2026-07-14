from django.contrib import admin
from .models import Menu, Booking


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'featured')
    list_editable = ('featured',)
    ordering = ('name',)
    search_fields = ('name', 'description')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'booking_date', 'booking_time', 'party_size')
    list_filter = ('booking_date',)
    search_fields = ('full_name', 'email', 'phone')
    ordering = ('-booking_date', '-booking_time')
