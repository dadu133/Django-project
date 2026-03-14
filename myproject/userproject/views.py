from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
def index(request):
    if request.user.is_authenticated:
        messages.success(request, "You are logged in.")
        return render(request,'index.html')
    else:
        messages.error(request, "Please log in to access this page.")
        return redirect('/user/login')
def loginuser(request):
    if request.method=='POST': 
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request, "You have been logged in.")
            return redirect('/user/index')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('/user/login')
    return render(request,'login.html')
def logoutuser(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('/user/login')


# harry->admin
# harsh->manisha1102