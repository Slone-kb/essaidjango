from django.db import models



# Create your models here.


class Produits(models.Model):
    nom=models.CharField(max_length=1000)
    description=models.TextField(blank=True, null=True)
    prix=models.DecimalField(max_digits=10, decimal_places=2)
    active=models.BooleanField()
    live=models.BooleanField()

    def __str__(self):
        return self.nom

class ImageProduits(models.Model):
    produit=models.ForeignKey(Produits, on_delete=models.CASCADE)
    image=models.ImageField(upload_to='produits/images/')

    def __str__(self):
        return f"{self.produit.nom} - {self.pk}"