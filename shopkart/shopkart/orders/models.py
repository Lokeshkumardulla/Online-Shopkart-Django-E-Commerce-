from django.conf import settings
from django.db import models

class Order(models.Model):
    STEPS = ["Placed", "Confirmed", "Shipped", "Out for delivery", "Delivered"]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, models.PROTECT, related_name="orders")
    address = models.TextField()
    delivery_charge = models.DecimalField(max_digits=8, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, default="Placed", choices=[(s, s) for s in STEPS + ["Cancelled"]])
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

class OrderItem(models.Model):
    order = models.ForeignKey(Order, models.CASCADE, related_name="items")
    product = models.ForeignKey("products.Product", models.PROTECT)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()

    def subtotal(self):
        return self.price * self.quantity
