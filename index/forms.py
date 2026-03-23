from django.forms import ModelForm
from .models import *
from django import forms


class CreateOrders(ModelForm):
    class Meta:
        model= FoodOrders
        fields = "__all__"