from django.forms import ModelForm
from django import forms
from .models import Albs
class uploadform(ModelForm):
    title = forms.TextInput()
    year = forms.IntegerField()
    song = forms.TextInput()
    class Meta:
        model = Albs
        fields = ['title','year','song']