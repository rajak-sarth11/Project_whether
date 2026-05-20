from django.shortcuts import render
from django.http import HttpResponse
def info(request):
    return HttpResponse("Hi this side Sarth Rajak")
# Create your views here.


# from django.views.generic.edit import FormView
# from .forms import FileFieldForm