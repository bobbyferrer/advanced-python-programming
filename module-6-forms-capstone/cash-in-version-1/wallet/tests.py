# wallet/tests.py
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .exceptions import InsufficientBalanceError, LimitExceededError
from .models import Contact, Transaction, Wallet


class WalletModelTests(TestCase):
    def setUp(self):
        self.wallet = Wallet.get_main()

    def test_top_up_and_pay(self):
        self.wallet.top_up(Decimal("1000"))
        self.wallet.pay(Decimal("250"))
        self.assertEqual(Wallet.get_main().balance, Decimal("750.00"))

    def test_pay_more_than_balance_raises(self):
        with self.assertRaises(InsufficientBalanceError) as caught:
            self.wallet.pay(Decimal("500"))
        self.assertEqual(caught.exception.short_by, Decimal("500"))

    def test_limit(self):
        with self.assertRaises(LimitExceededError):
            self.wallet.top_up(Decimal("100000.01"))


class PageTests(TestCase):
    fixtures = ["sample_wallet"]

    def test_pages_load(self):
        tx = Transaction.objects.get(pk=2)
        for url in [reverse("wallet:dashboard"), reverse("wallet:history"),
                    reverse("wallet:history") + "?kind=OUT",
                    tx.get_absolute_url(),
                    Contact.objects.get(slug="maria-santos").get_absolute_url()]:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertContains(self.client.get(reverse("wallet:dashboard")), "₱13,650.00")

    def test_unknown_contact_is_404(self):
        response = self.client.get("/contacts/nobody/")
        self.assertEqual(response.status_code, 404)

