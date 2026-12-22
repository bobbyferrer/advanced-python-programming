# wallet/views.py
from django.shortcuts import redirect, render
from django.views.generic import DetailView, ListView, TemplateView

from .forms import CashInForm
from .models import Contact, Transaction, Wallet


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context


class TransactionListView(ListView):
    model = Transaction
    template_name = "wallet/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related("contact")
        kind = self.request.GET.get("kind")
        if kind in Transaction.Kind.values:
            queryset = queryset.filter(kind=kind)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["kind"] = self.request.GET.get("kind", "")
        return context


class TransactionDetailView(DetailView):
    model = Transaction
    template_name = "wallet/transaction_detail.html"
    context_object_name = "transaction"


class ContactDetailView(DetailView):
    model = Contact
    template_name = "wallet/contact_detail.html"
    context_object_name = "contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["transactions"] = self.object.transactions.all()
        return context


def cash_in(request):
    wallet = Wallet.get_main()
    form = CashInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        wallet.top_up(form.cleaned_data["amount"])
        form.instance.kind = Transaction.Kind.CASH_IN
        saved = form.save()
        return redirect(saved)
    return render(request, "wallet/cash_in.html",
                  {"form": form, "wallet": wallet})
