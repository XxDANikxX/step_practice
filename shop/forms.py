from django import forms
from .models import *
from django.core.exceptions import ValidationError

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('title','category','description','image','stock_units','price')
        exclude = ('seller',) 

    def clean_image(self):
        image = self.cleaned_data.get('image')
        max_size = 10 * 1024 * 1024
        if image.size >= max_size:
            raise ValidationError('Большая картинка!')
        return image

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price < 100:
            raise ValidationError('Цена не может быть меньше 100')
        return price
