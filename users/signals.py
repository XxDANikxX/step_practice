from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from .models import CustomUser
from django.core.mail import send_mail
from random import randint

@receiver(post_save, sender = CustomUser)
def check_registration(sender, instance, created, **kwargs):
    subject = 'Поздравляем с регистрацией!'
    message = f'Привет, {instance.username}! Спасибо за регистрацию на нашем сайте!. Код подтверждения: {code()}'
    to_email = instance.email
    send_mail(
        subject= subject,
        message= message,
        from_email= None,
        recipient_list=[to_email]
    )
    print('Письмо отправлено!')

def code():
    for i in range(0,6):
        randint(0,9)
        return i