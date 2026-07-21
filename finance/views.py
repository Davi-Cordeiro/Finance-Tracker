from django.shortcuts import render

def Transaction(request):
    model = Transaction

    def queryset(self):
        return render(request, 'finance/transaction.html')
    