from django.shortcuts import render,redirect
from .models import departments,doctors
from .forms import BookingForm,contactform,registerform
from django.http import HttpResponse
from django.contrib.auth import authenticate,login
from django.contrib.auth.hashers import make_password,check_password

def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def booking(request):
    name = request.GET.get('name')
    form = BookingForm()
        
    
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'conformation.html')
        
    else:
        if name is None:
            pass
        else:
            data = doctors.objects.filter(doc_name = name).first()
            form = BookingForm(initial={"p_doc":data})
        return render(request,"booking.html",{'form':form})
    return render(request,"booking.html",{'form':form})





def doctors_view(request):
    data = doctors.objects.all()
  
    return render(request,"doctors.html",{"doctor": data})
def contact(request):
    if request.method == 'POST':
        form = contactform(request.POST)
        if form.is_valid():
            form.save()
            return render(request,"conformation.html")
            
            
        else:
            return render(request,"contact.html",{'form':contactform()})
    
    return render(request,"contact.html",{'form':contactform()})
def department(request):
    return render(request,"department.html",{'department':departments.objects.all()})
def doc_id(request,id):
    doctor = doctors.objects.get(id=id)
    return render(request,'doctor_id.html',{'doctor':doctor})


def register_view(request):
    if request.method == "POST":
        form = registerform(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect("/login")
    form = registerform()
    return render(request,'register_page.html',{'form':form})

def login_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        
    return render(request,'login_page.html')