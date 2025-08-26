from django.contrib import admin
from .models import Vehicule, Conducteur, Trajet, Entretien
from django.contrib.auth.models import User, Group

# ----------------------------------------
# Admin pour les véhicules
# ----------------------------------------
@admin.register(Vehicule)
class VehiculeAdmin(admin.ModelAdmin):
    list_display = ('marque', 'modele', 'immatriculation', 'type_vehicule', 'date_mise_en_service', 'kilometrage', 'actif')
    list_filter = ('type_vehicule', 'actif')
    search_fields = ('marque', 'modele', 'immatriculation')
    ordering = ('marque', 'modele')

# ----------------------------------------
# Admin pour les conducteurs
# ----------------------------------------
@admin.register(Conducteur)
class ConducteurAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'telephone', 'date_embauche', 'actif')
    list_filter = ('actif',)
    search_fields = ('nom', 'prenom', 'telephone')
    ordering = ('nom', 'prenom')

# ----------------------------------------
# Admin pour les trajets
# ----------------------------------------
@admin.register(Trajet)
class TrajetAdmin(admin.ModelAdmin):
    list_display = ('vehicule', 'conducteur', 'date_depart', 'date_arrivee', 'lieu_depart', 'lieu_arrivee', 'distance_km')
    list_filter = ('vehicule', 'conducteur')
    search_fields = ('lieu_depart', 'lieu_arrivee')
    ordering = ('date_depart',)

# ----------------------------------------
# Admin pour les entretiens
# ----------------------------------------
@admin.register(Entretien)
class EntretienAdmin(admin.ModelAdmin):
    list_display = ('vehicule', 'date', 'type_entretien', 'cout')
    list_filter = ('vehicule', 'type_entretien')
    search_fields = ('type_entretien',)
    ordering = ('-date',)

 
# ----------------------------------------
# Gestion des utilisateurs et rôles
# ----------------------------------------
admin.site.unregister(Group)  # Permet personnaliser les groupes
admin.site.unregister(User)   # Pour personnaliser la gestion des users

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_active', 'is_superuser')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email')
    ordering = ('username',)
    filter_horizontal = ('groups', 'user_permissions')
