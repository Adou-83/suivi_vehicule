from django import forms
from .models import Vehicule, Entretien, Conducteur, Trajet, Carburant, Assurance

class VehiculeForm(forms.ModelForm):
    class Meta:
        model = Vehicule
        fields = '__all__'
        widgets = {
            'marque': forms.TextInput(attrs={'class': 'form-control'}),
            'modele': forms.TextInput(attrs={'class': 'form-control'}),
            'immatriculation': forms.TextInput(attrs={'class': 'form-control'}),
            'type_vehicule': forms.Select(attrs={'class': 'form-select'}),
            'date_mise_en_service': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'kilometrage': forms.NumberInput(attrs={'class': 'form-control'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        
 
class EntretienForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d'],
    )

    class Meta:
        model = Entretien
        fields = ['date', 'type_entretien', 'cout', 'kilometrage']


 
class ConducteurForm(forms.ModelForm):
    class Meta:
        model = Conducteur
        fields = '__all__'
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'date_embauche': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class TrajetForm(forms.ModelForm):
    class Meta:
        model = Trajet
        fields = ['vehicule', 'conducteur', 'date_depart', 'date_arrivee',
                  'lieu_depart', 'lieu_arrivee', 'distance_km']
        widgets = {
            'vehicule': forms.Select(attrs={'class': 'form-select'}),
            'conducteur': forms.Select(attrs={'class': 'form-select'}),
            'date_depart': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'date_arrivee': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'lieu_depart': forms.TextInput(attrs={'class': 'form-control'}),
            'lieu_arrivee': forms.TextInput(attrs={'class': 'form-control'}),
            'distance_km': forms.NumberInput(attrs={'class': 'form-control'}),
        }

 
class CarburantForm(forms.ModelForm):
    class Meta:
        model = Carburant
        fields = ["date", "montant", "litres", "kilometrage"]  # pas de vehicule ici
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control'}),
            'litres': forms.NumberInput(attrs={'class': 'form-control'}),
            'kilometrage': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class AssuranceForm(forms.ModelForm):
    class Meta:
        model = Assurance
        fields = ['compagnie', 'numero_contrat', 'date_debut', 'date_fin', 'cout']
        widgets = {
            'compagnie': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_contrat': forms.TextInput(attrs={'class': 'form-control'}),
            'date_debut': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'cout': forms.NumberInput(attrs={'class': 'form-control'}),
        }
