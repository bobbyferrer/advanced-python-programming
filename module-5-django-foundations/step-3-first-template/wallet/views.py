# wallet/views.py
from django.shortcuts import render


def dashboard(request):
    wallet = {"owner": "Juan dela Cruz", "balance": 13650}
    recent = [
        {"title": "Sent to Grace Lim", "amount": 1500},
        {"title": "Cash in", "amount": 3000},
        {"title": "Sent to Ana Cruz", "amount": 350},
    ]
    context = {"wallet": wallet, "recent": recent}
    return render(request, "wallet/dashboard.html", context)
