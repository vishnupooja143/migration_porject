
# forms.py
from django import forms
from .models import own_table

class Form1(forms.ModelForm):
    class Meta:
        model = own_table
        fields = ['name_agent','last_name']

    # Add custom class to form field widget
    name_agent = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter agent name'}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Last name'}))
