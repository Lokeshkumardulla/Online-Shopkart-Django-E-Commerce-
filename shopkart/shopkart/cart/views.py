from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from products.models import Product
from .models import Cart, CartItem

def cart_count(request):
    if not request.user.is_authenticated:
        return {}
    n = CartItem.objects.filter(cart__user=request.user).aggregate(n=Sum("quantity"))["n"]
    return {"cart_count": n or 0}

@login_required
def view_cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    return render(request, "cart.html", {"cart": cart})

@login_required
@require_POST
@transaction.atomic
def add(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    Cart.objects.select_for_update().get(pk=cart.pk)
    item = CartItem.objects.filter(cart=cart, product=product).first()
    qty = item.quantity + 1 if item else 1
    if qty > product.stock:
        messages.error(request, f"Only {product.stock} in stock.")
    else:
        CartItem.objects.update_or_create(cart=cart, product=product, defaults={"quantity": qty})
        messages.success(request, "Added to cart.")
    return redirect("cart")

@login_required
@require_POST
def update(request, pk):
    item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
    action = request.POST.get("action")
    qty = {"inc": item.quantity + 1, "dec": item.quantity - 1, "remove": 0}.get(action, item.quantity)
    if qty < 1:
        item.delete()
    elif action == "inc" and qty > item.product.stock:
        messages.error(request, f"Only {item.product.stock} in stock.")
    else:
        item.quantity = qty
        item.save()
    return redirect("cart")
