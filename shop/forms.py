from django import forms
from .models import *


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('title','category','description','image','stock_units','price')
        exclude = ('seller',) 
