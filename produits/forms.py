from django import forms
from .models import Produits

class ProduitsForm(forms.ModelForm):
    class Meta:
        model = Produits
        fields = ['nom', 
                  'description', 
                  'prix', 
                  'active', 
                  'live'
                  ]
        widgets ={
        'description': forms.Textarea(attrs={'rows': 5, 'cols' :15  })
        }