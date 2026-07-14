# Little Lemon

A Django website for the Little Lemon restaurant: Home, About, Menu, and Book pages.
Menu items are managed via the Django admin and displayed alphabetically on the
Menu page, each linking to its own detail page.

## Setup
```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Then add menu items at http://127.0.0.1:8000/admin/ and view the site at
http://127.0.0.1:8000/
