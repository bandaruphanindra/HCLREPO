from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Hello World Example of PFSD Program")
def home1(request):
    return HttpResponse("we are in skill ")

