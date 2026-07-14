from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'full_name',
            'email',
            'phone',
            'booking_date',
            'booking_time',
            'party_size',
            'notes',
        ]
        labels = {
            'full_name': 'Full name',
            'booking_date': 'Date',
            'booking_time': 'Time',
            'party_size': 'Party size',
            'notes': 'Special requests',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+1 234 567 8900'}),
            'booking_date': forms.DateInput(attrs={'type': 'date'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time'}),
            'party_size': forms.NumberInput(attrs={'min': 1, 'max': 20}),
            'notes': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Any dietary requirements or notes'}),
        }
