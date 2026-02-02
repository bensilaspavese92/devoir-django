from django.db import models

# Create your models here.
class recette(models.Model):
    montant=models.IntegerField(default=0)
    immatriculation=models.CharField(max_length=20)
    nom_chauffeur=models.CharField(max_length=10)
    note=models.TextField(default=None)
    date_recette=models.DateField(auto_now=True)
    date_creation=models.DateField(auto_now=True)
    date_misAjour=models.DateField(auto_now=True)
  



    