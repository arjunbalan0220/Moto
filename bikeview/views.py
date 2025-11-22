from django.shortcuts import render,redirect
from.models import BikeView


def index(request):
    return render(request,"index.html")

def gear(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"gear.html",dict_bkview)

def gearless(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"gearless.html",dict_bkview)



def compname(request):
    return render(request,"compname.html")

def cnview(request):
    return render(request,"cnview.html")




def electric(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"electric.html",dict_bkview)
def prizerange(request):
    return render(request,"prizerange.html")



def royal(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"royal.html",dict_bkview)

def hero(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"hero.html",dict_bkview)

def honda(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"honda.html",dict_bkview)
def tvs(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"tvs.html",dict_bkview)

def yamaha(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"yamaha.html",dict_bkview)

def ola(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"ola.html",dict_bkview)



def prange1(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"prange1.html",dict_bkview)
def prange2(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"prange2.html",dict_bkview)
def prange3(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"prange3.html",dict_bkview)
def prange4(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"prange4.html",dict_bkview)



def comparebikes(request):
    dict_bkview={
        'bkview': BikeView.objects.all()
    }
    return render(request,"comparebikes.html",dict_bkview)
def compare(request):
    vname = request.GET.getlist('vname')
    bkview = BikeView.objects.filter(id__in=vname)
    return render(request, 'compare.html', {'bkview': bkview})

def viewbike(request):
    if request.method == 'POST':
        vname=request.POST.get('nam')
        bkview = BikeView.objects.filter(id__in=vname)
        return render(request,"viewbike.html", {'bkview': bkview})
    
    return render(request,"viewbike.html")