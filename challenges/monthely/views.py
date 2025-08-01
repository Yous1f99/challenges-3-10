from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound

# Create your views here.


def kisa(request, ali):
    test = None
    if ali == "jan":
        test = "This is a jan test"
    elif ali == "feb":
        test = "This is a feb test"
    elif ali == "mar":
        test = "This is a mar test"
    elif ali == "apr":
        test = "This is a apr test"
    elif ali == "may":
        test = "This is a may test"
    elif ali == "jun":
        test = "This is a jun test"
    elif ali == "jul":
        test = "This is a jul test"
    elif ali == "aug":
        test = "This is a aug test"

    elif ali == "sep":
        test = "This is a sep test"
    elif ali == "oct":
        test = "This is a oct test"
    elif ali == "nov":
        test = "This is a nov test"
    elif ali == "dec":
        test = "This is a dec test"
    else:
        return HttpResponseNotFound("This is not a valid month")
    return HttpResponse(f"<h1>{test}</h1>")
