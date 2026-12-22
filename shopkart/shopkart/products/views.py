from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import FilterForm, ReviewForm
from .models import Category, Product, Review

def active():
    return Product.objects.filter(is_active=True)

def home(request):
    best = active().filter(orderitem__isnull=False).annotate(sold=Sum("orderitem__quantity")).order_by("-sold")[:4]
    return render(request, "home.html", {"categories": Category.objects.all(), "sections": [
        ("Featured", active().filter(is_featured=True)[:4]),
        ("Trending", active().filter(is_trending=True)[:4]),
        ("Best sellers", best)]})

def product_list(request):
    form = FilterForm(request.GET)
    form.is_valid()
    d = form.cleaned_data
    items = active()
    if d.get("q"):
        items = items.filter(Q(name__icontains=d["q"]) | Q(description__icontains=d["q"]))
    if d.get("category"):
        items = items.filter(category__slug=d["category"])
    if d.get("min_price") is not None:
        items = items.filter(price__gte=d["min_price"])
    if d.get("max_price") is not None:
        items = items.filter(price__lte=d["max_price"])
    order = {"low": "price", "high": "-price"}.get(d.get("sort"), "-created")
    page = Paginator(items.order_by(order, "pk"), 12).get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)
    return render(request, "list.html", {"page": page, "d": d, "categories": Category.objects.all(), "query": params.urlencode()})

def detail(request, pk):
    product = get_object_or_404(active(), pk=pk)
    return render(request, "detail.html", {"p": product, "form": ReviewForm()})

@login_required
@require_POST
def review(request, pk):
    product = get_object_or_404(active(), pk=pk)
    form = ReviewForm(request.POST)
    if form.is_valid():
        Review.objects.update_or_create(product=product, user=request.user, defaults=form.cleaned_data)
        messages.success(request, "Review saved.")
    else:
        messages.error(request, "Choose a star rating.")
    return redirect("detail", pk=pk)
