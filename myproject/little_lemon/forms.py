from django import forms
from .models import User_login_info, Dish, Category



class Logform(forms.ModelForm):
    class Meta:
        model = User_login_info
        fields = '__all__'


class Dishform(forms.ModelForm):
    class Meta:
        model = Dish
        fields = '__all__'

class Categoryform(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
