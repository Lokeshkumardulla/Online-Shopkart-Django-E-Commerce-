from django.core.management.base import BaseCommand
from products.models import Category, Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        data = {"Electronics": [("Wireless earbuds", 1499), ("Smart watch", 2999)],
                "Fashion": [("Cotton T-shirt", 399), ("Running shoes", 1899)],
                "Home": [("Steel water bottle", 299), ("Desk lamp", 799)]}
        for cat, items in data.items():
            c, _ = Category.objects.get_or_create(slug=cat.lower(), defaults={"name": cat})
            for name, price in items:
                Product.objects.get_or_create(name=name, defaults={"category": c, "price": price, "stock": 20,
                    "description": f"Sample listing for {name.lower()}.", "is_featured": True, "is_trending": price < 1000})
        self.stdout.write("Sample products added.")
