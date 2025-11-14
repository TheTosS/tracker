from django.contrib import admin
from .models import Shipment

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ['drawing_number', 'quantity', 'shipment_date', 'status', 'created_at']
    list_filter = ['status', 'shipment_date']
    search_fields = ['drawing_number']
    list_editable = ['status']  # Можно менять статус прямо в списке