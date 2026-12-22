from django.contrib import admin
from payments.models import Payment
from .models import Order, OrderItem

class ItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ["product", "price", "quantity"]
    can_delete = False

class PaymentInline(admin.StackedInline):
    model = Payment
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "total", "status", "created"]
    list_editable = ["status"]
    list_filter = ["status"]
    readonly_fields = ["user", "address", "delivery_charge", "total"]
    inlines = [ItemInline, PaymentInline]
