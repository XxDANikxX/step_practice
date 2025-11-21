from django import forms
from .models import *
from django.core.exceptions import ValidationError


class SignUpForm(forms.ModelForm):
    password1 = forms.CharField(required=True, label='Пароль', widget=forms.PasswordInput())
    password2 = forms.CharField(required=True, label='Повторите пароль')
    class Meta:
        model = CustomUser
        fields = ('username','first_name','last_name','email','user_image','phone_number', 'password1', 'password2', 'role')

    def clean(self):
        cleaned = super().clean()
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 != password2:
            return ValidationError("Пароли не совпадают")
        return cleaned
    
    # def clean_username(self):
    #     username = self.cleaned_data.get('username')
    #     if username ...:
    #         ...
    #     return username

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get("password1")
        if password:
            user.set_password(password)
        if commit:
            user.save()
            if user.role == "seller":
                Seller.objects.create(user=user)
        return user

    def __init__(self, *args, **kwargs):
        super().__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs['class'] = 'НАЗВАНИЕ ВАШЕГО КЛАССА'

class SignInForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        required=True,
        label='Имя пользователя'
    )
    password = forms.CharField(
        max_length=150,
        required=True,
        label='Пароль'
    )
class ChangeUserForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        required=True,
        label='Введите новое имя пользователя'
    )
    password = forms.CharField(
        max_length=150,
        required=True,
        label='Введите новый пароль'
    )
    email = forms.CharField(
        max_length=150,
        required=True,
        label='Введите новую почту'
    )

class CodeVerify(forms.Form):
    code = forms.CharField(
        max_length=4,
        required=True,
        label='Введите код подтверждения'
    )