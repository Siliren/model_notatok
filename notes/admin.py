from django.contrib import admin
from .models import Category, Note

# Реєструємо моделі в адмінці.

admin.site.register(Category)
admin.site.register(Note)
