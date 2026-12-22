from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from cart.models import Cart
from payments.models import Payment
from products.models import Product
from .models import Order, OrderItem

def delivery_fee(subtotal):
    return 0 if subtotal >= 499 else 40

@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    if request.method == "POST":
        return place_order(request, cart.pk)
    if not cart.items.exists():
        return redirect("cart")
    subtotal = cart.total()
    return render(request, "checkout.html", {"cart": cart, "fee": delivery_fee(subtotal),
        "total": subtotal + delivery_fee(subtotal), "addresses": request.user.addresses.all()})

@transaction.atomic
def place_order(request, cart_pk):
    cart = Cart.objects.select_for_update().get(pk=cart_pk)
    items = list(cart.items.all())
    address_id = request.POST.get("address", "")
    address = request.user.addresses.filter(pk=address_id).first() if address_id.isdigit() else None
    if not items or not address or request.POST.get("method") != "COD":
        messages.error(request, "Check your cart, address and payment method.")
        return redirect("checkout" if items else "cart")
    # Lock product rows in a fixed order so two buyers cannot oversell or deadlock
    locked = {p.pk: p for p in Product.objects.select_for_update().filter(pk__in=[i.product_id for i in items]).order_by("pk")}
    for i in items:
        p = locked[i.product_id]
        if not p.is_active or i.quantity > p.stock:
            messages.error(request, f"{p.name}: only {p.stock if p.is_active else 0} available.")
            return redirect("cart")
    subtotal = sum(locked[i.product_id].price * i.quantity for i in items)
    fee = delivery_fee(subtotal)
    order = Order.objects.create(user=request.user, address=str(address), delivery_charge=fee, total=subtotal + fee)
    for i in items:
        p = locked[i.product_id]
        OrderItem.objects.create(order=order, product=p, price=p.price, quantity=i.quantity)
        p.stock -= i.quantity
        p.save(update_fields=["stock"])
    Payment.objects.create(order=order, method="COD", amount=order.total)
    cart.items.all().delete()
    messages.success(request, "Order confirmed.")
    return redirect("order", pk=order.pk)

@login_required
def history(request):
    return render(request, "orders.html", {"orders": request.user.orders.all()})

@login_required
def detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    reached = order.STEPS.index(order.status) if order.status in order.STEPS else -1
    steps = [(s, n <= reached) for n, s in enumerate(order.STEPS)]
    return render(request, "order.html", {"order": order, "steps": steps})
