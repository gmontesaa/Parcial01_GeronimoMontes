from django.shortcuts import render, redirect
from django.db.models import Avg
from .models import Flight
from .forms import FlightForm

def home(request):
    return render(request, 'flights/home.html')

def register_flight(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_flights')
    else:
        form = FlightForm()
    return render(request, 'flights/register.html', {'form': form})

def list_flights(request):
    flights = Flight.objects.all().order_by('price')
    return render(request, 'flights/list.html', {'flights': flights})

def stats_flights(request):
    total_nac  = Flight.objects.filter(type='Nacional').count()
    total_int  = Flight.objects.filter(type='Internacional').count()
    prom_nac   = Flight.objects.filter(type='Nacional').aggregate(Avg('price'))['price__avg']
    ctx = {'total_nacionales': total_nac, 'total_internacionales': total_int, 'promedio_nacionales': prom_nac}
    return render(request, 'flights/stats.html', ctx)
