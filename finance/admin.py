from django.contrib import admin
from .models import Transaction, category

admin.site.register(Transaction)
admin.site.register(category)