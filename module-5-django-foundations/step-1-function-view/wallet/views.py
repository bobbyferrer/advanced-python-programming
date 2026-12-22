# wallet/views.py
from django.http import HttpResponse


def home(request):
    return HttpResponse("Hello! My e-wallet is alive.")
