from django.contrib import admin
from .models import AccountBalance, Transaction, Category

admin.site.register(Transaction)
admin.site.register(AccountBalance)
admin.site.register(Category)