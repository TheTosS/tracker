from django.urls import path
from . import views

urlpatterns = [
    path('', views.lieferungen_liste, name='lieferungen_liste'),
    path('hinzufuegen/', views.lieferung_hinzufuegen, name='lieferung_hinzufuegen'),
    path('bearbeiten/<int:lieferung_id>/', views.lieferung_bearbeiten, name='lieferung_bearbeiten'),
    path('loeschen/<int:lieferung_id>/', views.lieferung_loeschen, name='lieferung_loeschen'),
    path('status/<int:lieferung_id>/<str:neuer_status>/', views.status_aktualisieren, name='status_aktualisieren'),
    path('empfangen/<int:lieferung_id>/', views.als_empfangen_markieren, name='als_empfangen_markieren'),
]