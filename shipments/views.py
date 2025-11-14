from django.shortcuts import render, redirect
from .models import Shipment
from .forms import ShipmentForm

def shipment_list(request):
    shipments = Shipment.objects.all().order_by('-created_at')
    return render(request, 'shipments/shipment_list.html', {'shipments': shipments})

def add_shipment(request):
    if request.method == 'POST':
        form = ShipmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('shipment_list')
    else:
        form = ShipmentForm()
    return render(request, 'shipments/add_shipment.html', {'form': form})