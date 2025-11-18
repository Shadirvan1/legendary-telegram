from django.shortcuts import render
from .models import departments,doctors
from .forms import BookingForm
def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'conformation.html')

    form = BookingForm()
    return render(request,"booking.html",{'form':form})
def doctors_view(request):
    data = doctors.objects.all()
    return render(request,"doctors.html",{"doctor": data})
def contact(request):
    return render(request,"contact.html")
def department(request):
   
    return render(request,"department.html",{'department':departments.objects.all()})
