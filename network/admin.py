from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import NetworkNode, Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "model", "release_date")
    search_fields = ("name", "model")

@admin.action(description="Очистить задолженность перед поставщиком")
def clear_debt(modeladmin, request, queryset):
    queryset.update(debt_to_supplier=0)

@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "city", "country", "supplier_link", "debt_to_supplier", "created_at")
    list_filter = ("city", "type", "country")
    search_fields = ("name", "city", "country", "email")
    actions = [clear_debt]
    autocomplete_fields = ("supplier", "products")

    def supplier_link(self, obj):
        if obj.supplier_id:
            url = reverse("admin:network_networknode_change", args=[obj.supplier_id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier)
        return "—"
    supplier_link.short_description = "Поставщик"
