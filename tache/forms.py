from .models import Tache
from django import forms

class TacheForm(forms.ModelForm):
    class Meta:
        model= Tache
        fields=[
            'nom',
            'description',
            'date_creation',
            'fait',
        ]
        widgets={
            'description': forms.Textarea(attrs={'rows': 5, 'cols' : 15})
        }