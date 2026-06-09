import threading
from django.db import transaction
from django.shortcuts import render
from django.http import HttpResponse
from .models import Signal

# Create your views here.
def test_signal(request):
    print(f"Caller thread: {threading.current_thread().name}")
    print("1) Before Save")
    Signal.objects.create(name="test")
    print("3) After Save")
    return HttpResponse("Check terminal")
def test_transaction(request):
    try:
        with transaction.atomic():
            Signal.objects.create(name="transaction_test")
            print("Signal fired inside transaction")
            raise Exception("Forcing rollback")
    except Exception as e:
        print(f"Exception:{e}")
        print("Transaction rolled back")
    count=Signal.objects.filter(name="transaction_test").count()
    print(f"Records in db after rollback {count}")
    return HttpResponse("Check terminal")