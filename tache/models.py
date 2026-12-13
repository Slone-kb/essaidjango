from django.db import models

# Create your models here.

class Tache(models.Model):
    nom=models.CharField(max_length=100)
    description=models.CharField()
    date_creation=models.DateField()
    fait=models.BooleanField()