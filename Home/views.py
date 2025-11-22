from django.shortcuts import render,redirect
from django.http import HttpResponse
from.models import Contactus

def index(request):
    #return HttpResponse("Hello Welcome")
    
    return render(request,"index.html")

def contactus(request):
   if request.method=="POST":
        uname=request.POST["uname"]
        email=request.POST["email"]
        message=request.POST["message"]
        contactus=Contactus(uname=uname,email=email,message=message)
        contactus.save()
        return redirect('Home')
   return render(request,"contactus.html")
    
