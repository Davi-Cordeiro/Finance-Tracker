from finance import views
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('', views.Transaction, name='Transaction'),
]
