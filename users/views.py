from django.shortcuts import render,redirect
from .models import *
from .forms import SignUpForm
# Create your views here.

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('https://www.youtube.com/')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form':form})

def signin(request):
    ...

def signout(request):
    ...