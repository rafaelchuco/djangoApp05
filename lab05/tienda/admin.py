from django.contrib import admin
from django.db.models import F
from .models import Categoria, Producto, Cliente

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "pub_date")
    search_fields = ("nombre",)
    list_filter = ("pub_date",)

@admin.action(description="Incrementar stock en +20")
def incrementar_stock_20(modeladmin, request, queryset):
    queryset.update(stock=F('stock') + 20)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "categoria", "precio", "stock", "pub_date")
    list_filter = ("categoria", "pub_date")
    search_fields = ("nombre",)
    autocomplete_fields = ("categoria",)
    actions = [incrementar_stock_20]

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("id", "apellidos", "nombres", "dni", "telefono", "email", "pub_date")
    search_fields = ("dni", "apellidos", "nombres", "email")
    list_filter = ("pub_date",)
