from django.shortcuts import render,redirect
from .models import Register
from django.contrib import messages

def index(request):
    #return HttpResponse("Hello Welcome")
    return render(request,"index.html")
    
def signin(request):
    if request.method=="POST":
        name=request.POST["name"]
        password=request.POST["password"]
        user=Register.objects.filter(name=name,password=password).first()
        if user is None:
            messages.error(request,'Invalid Password')
            return redirect('register')
        else:
            request.session['uname']=name
            return redirect('Home')
    return render(request,'signin.html')
def register(request):
    if request.method=="POST":
        name=request.POST["name"]
        phone=request.POST["phone"]
        email=request.POST["email"]
        
        password=request.POST["password"]
        myreg=Register(name=name,phone=phone,email=email,password=password)
        myreg.save()
        return redirect('signin')
    return render(request,"register.html")

