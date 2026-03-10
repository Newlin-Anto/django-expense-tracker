from django.shortcuts import render, redirect
from .models import Expense
from .forms import ExpenseForm


def expense_list(request):
    expenses = Expense.objects.all()
    category = request.GET.get('category')
    date = request.GET.get('date')
    if category:
        expenses = expenses.filter(category=category)
    if date:
        expenses = expenses.filter(date=date)
    total = sum(exp.amount for exp in expenses)
    return render(request, 'index.html', {
        'expenses': expenses,
        'total': total
    })

def home(request):
    return render(request, 'home.html')


def add_expense(request):
    if request.method == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ExpenseForm()

    return render(request, 'add_expense.html', {'form': form})