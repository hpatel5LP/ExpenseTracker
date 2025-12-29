from django.shortcuts import render, redirect
from .models import Expense
from django.db.models import Sum

def index(request):
    expenses = Expense.objects.all().order_by('-date')
    # This line calculates the sum of all 'amount' fields
    total_amount = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    
    if request.method == "POST":
        title = request.POST.get('title')
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        date = request.POST.get('date')
        
        Expense.objects.create(title=title, amount=amount, category=category, date=date)
        return redirect('index')

    return render(request, 'index.html', {
        'expenses': expenses,
        'total_amount': total_amount
    })

def delete_expense(request, id):
    Expense.objects.get(id=id).delete()
    return redirect('index')