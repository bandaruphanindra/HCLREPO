from django.contrib import auth
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import faculty, student, contactus,datetime1
from .forms import Form1, Form2, Form3
from django.core.mail import send_mail
import datetime
import time


# Create your views here.
def function1(request):
    return HttpResponse("<h1>Hello this is HomePage</h1>")


def function7(request):
    return HttpResponse("<h1>2100030123 - Mr.ABC</h1>")


def function2(request):
    return render(request, 'Homepage.html')


def function3(request):
    return render(request, 'Contact.html')


def function4(request):
    return render(request, 'Reviewdetails.html')


from .forms import *
from .models import faculty, student


# Create Employee...
def register1(request):
    if request.method == "POST":
        username1 = request.POST['username']
        username = int(username1)
        password = request.POST['password']
        cpassword = request.POST['cpassword']
        if len(username1) == 4:
            data = faculty(username=username, password=password, cpassword=cpassword)
            data.save()
            return HttpResponse("<h1>Registered fac</h1>")
        elif len(username1) == 10:
            data = student(username=username, password=password, cpassword=cpassword)
            data.save()
            return HttpResponse("<h1>Registered student</h1>")
        else:
            return HttpResponse("<h1>no student / fac</h1>")
    else:
        return HttpResponse("<h1>Registered123</h1>")


def login1(request):
    if request.method == "POST":
        username1 = request.POST.get('username')
        username = int(username1)
        password = request.POST.get('password')
        if len(username1) == 4:
            form = Form1(request.POST)
            if Form1.is_valid():
                form.save()
                user1 = authenticate(username=username, password=password)
                if user1 is None:
                    return HttpResponse("<h1>Registered Faculty</h1>")
        elif len(username1) == 10:
            form = Form2(request.POST)
            if Form2.is_valid():
                form.save()
                user1 = authenticate(username=username, password=password)
                if user1 is None:
                    return HttpResponse("<h1>Registered student</h1>")
        else:
            return HttpResponse("<h1>Wrong Username and password</h1>")


def function5(request):
    return render(request, 'try.html')


def function6(request):
    return render(request, 'Review1.html')


def businesssystem(request):
    return render(request, 'BusinessSystem.html')


def contactus1(request):
    if request.method == "POST":
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        email = request.POST['email']
        comment = request.POST['comment']
        tosend= comment + '-------------------- This is just the copy of comment what you have posted in MMS System'
        data = contactus(firstname=firstname, lastname=lastname, email=email, comments=comment)
        data.save()
        send_mail(
            'Thank You for Contacting MMS System',
            tosend,
            'phaninaidubandaru@gmail.com',
            [email],
            fail_silently=False,
        )
        return HttpResponse("<h1><center>Mail Sent</center></h1>")
        # return render(request, 'Homepage.html')
    else:
        HttpResponse("<h1>error</h1>")

def mail1(request):
    send_mail(
        'Test Mail Using Django Framework',
        'Hello Sir/Mam',
        'justw9090@gmail.com',
        ['deepak@kluniversity.in'],
        fail_silently = False,
    )
    return HttpResponse("<h1><center>Mail Sent</center></h1>")

def function8(request):
    variable1 = time.asctime(time.localtime(time.time()))
    data = datetime1(time12=variable1)
    data.save()
    return HttpResponse(variable1)