from django.shortcuts import render, redirect, get_object_or_404
from .models import Lieferung
from .forms import LieferungForm

def lieferungen_liste(request):
    lieferungen = Lieferung.objects.all().order_by('-erstellt_am')
    return render(request, 'shipments/lieferungen_liste.html', {'lieferungen': lieferungen})

def lieferung_hinzufuegen(request):
    if request.method == 'POST':
        form = LieferungForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lieferungen_liste')
    else:
        form = LieferungForm()
    return render(request, 'shipments/lieferung_hinzufuegen.html', {'form': form})

def lieferung_bearbeiten(request, lieferung_id):
    lieferung = get_object_or_404(Lieferung, id=lieferung_id)
    if request.method == 'POST':
        form = LieferungForm(request.POST, instance=lieferung)
        if form.is_valid():
            form.save()
            return redirect('lieferungen_liste')
    else:
        form = LieferungForm(instance=lieferung)
    return render(request, 'shipments/lieferung_bearbeiten.html', {'form': form, 'lieferung': lieferung})

def lieferung_loeschen(request, lieferung_id):
    lieferung = get_object_or_404(Lieferung, id=lieferung_id)
    if request.method == 'POST':
        lieferung.delete()
    return redirect('lieferungen_liste')

def status_aktualisieren(request, lieferung_id, neuer_status):
    lieferung = get_object_or_404(Lieferung, id=lieferung_id)
    if request.method == 'POST':
        lieferung.status = neuer_status
        lieferung.save()
    return redirect('lieferungen_liste')

def als_empfangen_markieren(request, lieferung_id):
    lieferung = get_object_or_404(Lieferung, id=lieferung_id)
    if request.method == 'POST':
        lieferung.status = 'empfangen'
        lieferung.save()
    return redirect('lieferungen_liste')