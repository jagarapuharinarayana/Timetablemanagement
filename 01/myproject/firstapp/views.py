from django.shortcuts import render,redirect
from django.http import HttpResponse
def home(request):
    # return HttpResponse("Hello Django Project")
    return render(request,'create.html',{})


# Create your views here.
