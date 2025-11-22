from django.shortcuts import render,redirect
from.models import SellandBuy
from .forms import BikeForm

def index(request):
    #return HttpResponse("Hello Welcome")
    return render(request,"index.html")
def  sell(request):
    if request.method=="POST":
        form = BikeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()  
            return redirect('Home')
        else:
            
            print(form.errors)
            
            return render(request, 'sell.html', {'form': form, 'errors': form.errors})
    else:
        form = BikeForm()

    return render(request,"sell.html",{'form': form})
def buy(request):
    dict_sbview={
        'sbview': SellandBuy.objects.all()
    }
    return render(request,"buy.html",dict_sbview)