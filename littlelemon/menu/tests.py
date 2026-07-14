from django.test import TestCase
from django.urls import reverse
from .models import Menu, Booking


class MenuAppTests(TestCase):
    def setUp(self):
        Menu.objects.create(name='Falafel', price=8.50, description='Crispy chickpea patties', featured=True)
        Menu.objects.create(name='Baklava', price=5.00, description='Sweet phyllo dessert')
        Menu.objects.create(name='Hummus', price=6.50, description='Creamy chickpea dip')

    def test_homepage_renders_featured_items(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Featured dishes')
        self.assertContains(response, 'Falafel')

    def test_menu_page_displays_items_alphabetically(self):
        response = self.client.get(reverse('menu'))
        self.assertEqual(response.status_code, 200)
        items = list(response.context['menu_items'].values_list('name', flat=True))
        self.assertEqual(items, sorted(items))
        self.assertContains(response, 'Baklava')
        self.assertContains(response, 'Hummus')
        self.assertContains(response, 'Falafel')

    def test_menu_item_page_shows_details(self):
        item = Menu.objects.get(name='Falafel')
        response = self.client.get(reverse('menu_item', args=[item.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, item.name)
        self.assertContains(response, f'${item.price}')
        self.assertContains(response, item.description)

    def test_booking_form_submission_creates_booking(self):
        data = {
            'full_name': 'Jane Doe',
            'email': 'jane@example.com',
            'phone': '+1 555 123 4567',
            'booking_date': '2026-08-01',
            'booking_time': '19:00',
            'party_size': 4,
            'notes': 'Window table, please.',
        }
        response = self.client.post(reverse('book'), data)
        self.assertRedirects(response, reverse('book_success'))
        self.assertTrue(Booking.objects.filter(email='jane@example.com').exists())
