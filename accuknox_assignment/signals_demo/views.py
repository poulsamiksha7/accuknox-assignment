from django.shortcuts import render
from django.http import HttpResponse
from .models import Signal

# Create your views here.
def test_signal(request):
    print("1) Before Save")
    Signal.objects.create(name="test")
    print("3) After Save")
    return HttpResponse("Check terminal")
