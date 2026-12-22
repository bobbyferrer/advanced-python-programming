# file: wallet/admin.py
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["created_at", "kind", "amount", "contact", "note"]
    list_editable = ["amount"]
    list_filter = ["kind", "contact"]
