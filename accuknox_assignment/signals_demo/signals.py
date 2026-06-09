import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Signal

@receiver(post_save,sender=Signal)
def prove_synchronous(sender,instance,**kwargs):
    print("2) Signals fired inside receiver")
    print(f"Signal thread: {threading.current_thread().name}")