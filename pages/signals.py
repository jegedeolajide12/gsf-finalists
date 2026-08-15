# finalists/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Finalist
from .utils import generate_qr_code

@receiver(post_save, sender=Finalist)
def create_qr_code(sender, instance, created, **kwargs):
    if created and not instance.qr_code:
        generate_qr_code(instance)
        instance.save()