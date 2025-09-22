from django.db import models

class Vehicule(models.Model):
    TYPE_CHOICES = [
        ('voiture', 'Voiture'),
        ('camion', 'Camion'),
        ('moto', 'Moto'),
    ]

    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    immatriculation = models.CharField(max_length=20, unique=True)
    type_vehicule = models.CharField(max_length=20, choices=TYPE_CHOICES)
    date_mise_en_service = models.DateField()
    kilometrage = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.marque} {self.modele} ({self.immatriculation})"


class Entretien(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name='entretiens')
    date = models.DateField()
    type_entretien = models.CharField(max_length=100)
    cout = models.DecimalField(max_digits=10, decimal_places=2)
    kilometrage = models.IntegerField()

    def __str__(self):
        return f"{self.type_entretien} - {self.vehicule}"

 

class Conducteur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    date_embauche = models.DateField()
    actif = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nom} {self.prenom}"


class Trajet(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE)
    conducteur = models.ForeignKey(Conducteur, on_delete=models.CASCADE)
    date_depart = models.DateTimeField()
    date_arrivee = models.DateTimeField()
    lieu_depart = models.CharField(max_length=200)
    lieu_arrivee = models.CharField(max_length=200)
    distance_km = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return f"{self.lieu_depart} → {self.lieu_arrivee} ({self.vehicule})"


        
class Carburant(models.Model):
    vehicule = models.ForeignKey("Vehicule", on_delete=models.CASCADE, related_name="carburants")
    date = models.DateField()
    montant = models.DecimalField(max_digits=10, decimal_places=2)  # montant payé
    litres = models.DecimalField(max_digits=7, decimal_places=2)  # quantité en litres
    prix_litre = models.DecimalField(max_digits=7, decimal_places=2, blank=True, null=True)  # auto-calculable
    kilometrage = models.PositiveIntegerField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.litres and self.montant:
            self.prix_litre = self.montant / self.litres
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.vehicule} - {self.date} : {self.montant} FCFA"


class Assurance(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name='assurances')
    compagnie = models.CharField(max_length=100, blank=True, null=True)
    numero_contrat = models.CharField(max_length=50, blank=True, null=True)
    date_debut = models.DateField()
    date_fin = models.DateField()
    cout = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Assurance {self.vehicule} ({self.date_debut} - {self.date_fin})"