from django.db import models
from django.urls import reverse

# Create your models here.
class Cours(models.Model):
    nom=models.CharField(max_length=100)
    description=models.CharField(max_length=1000) 
    date=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nom

    def get_absolute_url_for_details_cours(self):
        return reverse('cours:details_cours', kwargs= {'pk': self.pk})

    def get_absolute_url_for_delete_cours(self):
        return reverse('cours:delete_cours', kwargs= {'pk': self.pk})