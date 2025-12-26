from django.shortcuts import render
from django.http import HttpResponse
from django.core.mail import send_mail
import csv
from .models import d123
# Create your views here.
def secondpage(request):
    return HttpResponse("<h1> <center> This is Printing from Second <br> App of the same project <center></h1>")

def thirdpage(request):
    return HttpResponse("<h1> <center> This is Printing from Third Page <br> From Second App of the same project <center></h1>")

def photo(request):
    return render(request,'photo.html')

def login(request):
    return render(request,'login.html')

import datetime
import time
def function8(request):
    variable1 = time.asctime(time.localtime(time.time()))
    # var1 = datetime.datetime.now()
    data = d123(time123=variable1)
    data.save()
    return HttpResponse(variable1)

