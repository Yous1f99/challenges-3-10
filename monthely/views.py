from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect

# Create your views here.

kisa2 = {
    "jan": "This is a jan test",
    "feb": "This is a feb test",
    "mar": "This is a mar test",
    "apr": "This is a apr test",
    "may": "This is a may test",
    "jun": "This is a jun test",
    "jul": "This is a jul test",
    "aug": "This is a aug test",
    "sep": "This is a sep test",
    "oct": "This is a oct test",
    "nov": "This is a nov test",
    "dec": "This is a dec test"
}


def kisa_number(request, ali):
    mon = list(kisa2.keys())
    if ali > len(kisa2):
        return HttpResponseNotFound("Month not found")

    redirect = mon[ali-1]
    return render(request,"test1/index.html",{"text":mon}) 


def kisa(request, ali):
    try:
        test = kisa2[ali]
        return HttpResponse(test)
    except:
        return HttpResponseNotFound("Month not found")
