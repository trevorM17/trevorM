from django.contrib import admin
from .models import Product, Purchase, Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("name", "contact_email", "phone", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "contact_email")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("sku", "name", "category", "unit_price", "stock_quantity", "reorder_level", "supplier")
    list_filter = ("category", "supplier")
    search_fields = ("sku", "name", "category")


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "supplier", "quantity", "unit_cost", "status", "created_at", "received_at")
    list_filter = ("status", "supplier", "created_at")
    search_fields = ("product__sku", "product__name", "supplier__name")
