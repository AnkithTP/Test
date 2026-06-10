from django.shortcuts import render
from .models import Account


def create_account(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        account_type = request.POST.get('account_type')
        balance = request.POST.get('balance')

        Account.objects.create(
            name=name,
            email=email,
            account_type=account_type,
            balance=balance
        )

    return render(request, 'create_account.html')

def view_balance(request,id):
    account=Account.objects.get(id=id)

    return render(request,'view_balance.html',{'account':account})