from django.db import models

class Payment(models.Model):
    order = models.OneToOneField("orders.Order", models.CASCADE, related_name="payment")
    method = models.CharField(max_length=20, choices=[("COD", "Cash on Delivery")])
    status = models.CharField(max_length=10, default="Pending", choices=[(s, s) for s in ("Pending", "Paid", "Failed")])
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    transaction_id = models.CharField(max_length=100, blank=True)
