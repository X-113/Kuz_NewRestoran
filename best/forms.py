from django import forms
from .models import Category, Taom


class CtgForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"





