from django import forms
from .models import Chef, Food, Customer, Order, OrderComplete


class ChefForm(forms.ModelForm):
    class Meta:
        model = Chef
        fields = ['chef_name', 'chef_family']


class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        fields = ['food_name']


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['customer_name', 'customer_family']


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'food']


class OrderCompleteForm(forms.ModelForm):
    class Meta:
        model = OrderComplete
        fields = ['chef', 'order']