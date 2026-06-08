from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate
# Create your views here.
def login_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('password')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('dashboard')
        else:
            return redirect('register')

    return render(request,'index.html')

def register(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('password')
        User.objects.create_user(username=a,password=b)
        return redirect('login_page')
    return render(request,'register.html')

def dashboard(request):
    return render(request,'dashboard.html')
