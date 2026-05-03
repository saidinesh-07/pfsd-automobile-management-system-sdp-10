from django.http import HttpResponse
from django.shortcuts import render
from . import views

# Create your views here.

def displayText(request):
    return HttpResponse(render, 'home.html')
