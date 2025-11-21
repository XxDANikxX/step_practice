from django.shortcuts import render,redirect
from .models import *
from .forms import SignUpForm, SignInForm, ChangeUserForm, CodeVerify
from django.contrib.auth import authenticate, login, logout
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required

# Create your views here.

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            form.commit = False
            return redirect('users:verify_code')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form':form})

def signin(request):
    if request.method == 'POST':
        form = SignInForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('shop:product_list')
            else:
                error_message = 'Неверный логин или пароль'
                return render(request, 'signin.html', {"form":form, "error_message":error_message})
    else:
        form = SignInForm()
    return render(request, 'signin.html', {"form":form})

def signout(request):
    logout(request)
    return redirect('users:signin')



def verify_code(request):
    if request.method == 'POST':
        form = CodeVerify(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:signin')
    else:
        return


# @login_required

# def change_user(request, id):
#     if request.method == 'POST':
#         change_user_form = ChangeUserForm(request.POST)
#         username = CustomUser.objects.filter('name')
#         password = CustomUser.objects.filter('password1')
#         email = CustomUser.objects.filter('email')
#         if form.is_valid():
#             username = form.cleaned_data.get('name')
#             password = form.cleaned_data.get('password1')
#             email = form.cleaned_data.get('email')
#         if username and password and email is not None:
#             request, username, password, email
#             return redirect('shop:product_list')
#         else:
#             error_message = 'Неверный логин или пароль'
#             return render(request, 'signin.html', {"form":form, "error_message":error_message})
#     else:
#         form = SignInForm()
#     return render(request, 'signin.html', {"form":form})
