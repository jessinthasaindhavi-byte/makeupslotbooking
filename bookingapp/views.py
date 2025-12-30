from django.shortcuts import render,redirect
from .models import Service,BookingDetails

# Create your views here.

def index(request):
    Services=Service.objects.all()
    return render(request, 'index.html', {'Service':Services})

def more(request):
    Services = Service.objects.all()

    if request.method == "POST":
        BookingDetails.objects.create(
            cname=request.POST.get('cname'),
            cnumber=request.POST.get('cnumber'),
            cservice=request.POST.get('cservice'),
            cvenue=request.POST.get('cvenue'),
            cevent=request.POST.get('cevent'),
            cdate=request.POST.get('cdate'),
            slotfrom=request.POST.get('slotfrom'),
            slotto=request.POST.get('slotto'),
        )
        return redirect('more')  # reload page after submit

    return render(request, 'more.html', {'Service': Services})
    

