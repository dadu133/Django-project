# Create your views here.
from django.shortcuts import render,HttpResponse,redirect
from django.contrib import messages
from home.models import Contact
from datetime import datetime
def index(request):
    if request.user.is_authenticated:
        messages.success(request, "You are logged in.")
        return render(request,'index.html')
    else:
        messages.error(request, "Please log in to access this page.")
        return redirect('/user/login')
def about(request):
    messages.info(request, "Welcome to the about page.")
    return render(request,'about.html')
def service(request):
    messages
    return render(request,'service.html')
def contact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        phone=request.POST.get("phone") 
        desc=request.POST.get("desc")
        contact=Contact(name=name,email=email,phone=phone,desc=desc,date=datetime.today())
        contact.save()
        messages.success(request, "Your message has been sent successfully.")
    return render(request,'contact.html')
