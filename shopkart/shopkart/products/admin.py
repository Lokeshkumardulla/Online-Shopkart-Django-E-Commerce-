from django.contrib import admin
from .models import Category, Product, Review

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ["name"]}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "is_featured", "is_trending", "is_active"]
    list_editable = ["price", "stock", "is_featured", "is_trending", "is_active"]
    list_filter = ["category"]
    search_fields = ["name"]

admin.site.register(Review)
