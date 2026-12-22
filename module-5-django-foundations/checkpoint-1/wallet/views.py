from django.views.generic import TemplateView


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = {"owner": "Juan dela Cruz",
                             "balance": 13650}
        context["recent"] = [
            {"title": "Sent to Grace Lim", "amount": 1500},
            {"title": "Cash in", "amount": 3000},
            {"title": "Sent to Ana Cruz", "amount": 350},
        ]
        return context
