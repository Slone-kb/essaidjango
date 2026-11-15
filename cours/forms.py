from django import forms
from .models import Cours

class CoursForm(forms.ModelForm):
    class Meta:
        model= Cours
        fields=['nom',
                 'description'
                 ]
        widgets={
           ' nom':forms.TextInput(attrs={'placeholder': 'Entrez le nom du cours', 'Label': 'le nom de la formation','initial' : 'Entrer votre nom'}),
            'description':forms.Textarea(attrs={'placeholder':'entrer la description du cours'}),
         
     } 