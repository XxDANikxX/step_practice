from django.shortcuts import render,redirect
from .models import *
from users.models import *
from .forms import *
from django.contrib.auth.decorators import login_required

# def check_login(func):
#     def wrapper(*args, **kwargs):
#         if not args[0].request.users.is_authenticated:
#             return redirect('users:signin')
#         return func(*args, **kwargs)
#     return wrapper

@login_required(login_url='users:signin')
def add_product(request):
    if not request.user.is_seller():
        return redirect('shop:product_list')
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            seller = Seller.objects.get(user = request.user)
            product.seller = seller
            product.save()
            return redirect('shop:product_list')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {"form":form})

def product_list(request):
    if not request.user.is_authenticated:
        return redirect('users:signin')
    all_product = Product.objects.all()
    return render(request, 'product_list.html', {'all_product':all_product})



