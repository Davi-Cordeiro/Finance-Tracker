from django.shortcuts import render

def Transaction(request):
    return render(request, 'finance/transaction.html')
    