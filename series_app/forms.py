from django import forms
from .models import Dads_Series

class RegisterSeriesForm(forms.ModelForm):
    class Meta:
        model =  Dads_Series 
        fields = '__all__' 
