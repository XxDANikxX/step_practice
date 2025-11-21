from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from .models import CustomUser, AcrivationCode
from django.core.mail import send_mail
from random import randint

@receiver(post_save, sender = CustomUser)
def check_registration(sender, instance, created, **kwargs):
    subject = 'Поздравляем с регистрацией!'
    message = AcrivationCode.create_for_user()
    to_email = instance.email
    code = f'Код подтверждения{code}'
    send_mail(
        subject= subject,
        message= message,
        from_email= None,
        recipient_list=[to_email],
        code = code 
    )
    
