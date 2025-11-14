from django.contrib import admin
from .models import Lieferung

@admin.register(Lieferung)
class LieferungAdmin(admin.ModelAdmin):
    list_display = ['zeichnungs_nummer', 'menge', 'lieferdatum', 'status', 'erstellt_am']
    list_filter = ['status', 'lieferdatum']
    search_fields = ['zeichnungs_nummer']
    list_editable = ['status']