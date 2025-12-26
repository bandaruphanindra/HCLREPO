from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("we have sdp project on 30-08-2023 at 3:30")
