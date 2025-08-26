from django.urls import path
from . import views



urlpatterns = [
    # Véhicules
    path('', views.liste_vehicules, name='liste_vehicules'),
    path('ajouter/', views.ajouter_vehicule, name='ajouter_vehicule'),
    path('<int:pk>/', views.vehicule_detail, name='detail_vehicule'),
    path('<int:vehicule_id>/modifier/', views.modifier_vehicule, name='modifier_vehicule'),
    path('<int:vehicule_id>/supprimer/', views.supprimer_vehicule, name='supprimer_vehicule'),
    path('<int:vehicule_id>/entretien/ajouter/', views.ajouter_entretien, name='ajouter_entretien'),

    # Entretiens
    path('entretiens/modifier/<int:entretien_id>/', views.modifier_entretien, name='modifier_entretien'),
    path('entretiens/supprimer/<int:entretien_id>/', views.supprimer_entretien, name='supprimer_entretien'),
    # Ajouter après l'ajout d'entretien
    path('<int:vehicule_pk>/carburant/ajouter/', views.ajouter_carburant, name='ajouter_carburant'),


    # Conducteurs
    path('conducteurs/', views.liste_conducteurs, name='liste_conducteurs'),
    path('conducteurs/ajouter/', views.ajouter_conducteur, name='ajouter_conducteur'),
    path('conducteurs/modifier/<int:conducteur_id>/', views.modifier_conducteur, name='modifier_conducteur'),
    path('conducteurs/supprimer/<int:conducteur_id>/', views.supprimer_conducteur, name='supprimer_conducteur'),

    # Trajets
    path('trajets/', views.liste_trajets, name='liste_trajets'),
    path('trajets/ajouter/', views.ajouter_trajet, name='ajouter_trajet'),
    path('trajets/modifier/<int:trajet_id>/', views.modifier_trajet, name='modifier_trajet'),
    path('trajets/supprimer/<int:trajet_id>/', views.supprimer_trajet, name='supprimer_trajet'),

    # Export Excel
    path('vehicules/export/', views.exporter_vehicules_excel, name='exporter_vehicules_excel'),
    path('exporter/conducteurs/', views.exporter_conducteurs_excel, name='exporter_conducteurs_excel'),
    path('vehicules/<int:vehicule_id>/exporter/entretiens/', views.exporter_entretiens_excel, name='exporter_entretiens_excel'),
    path('vehicules/<int:vehicule_id>/exporter/trajets/', views.exporter_trajets_excel, name='exporter_trajets_excel'),
    path('exporter/carburants/', views.exporter_carburants_excel, name='exporter_carburants_excel'),
    # Export global détail d’un véhicule
    path('vehicules/<int:vehicule_id>/exporter/detail/', views.exporter_detail_vehicule_excel, name='exporter_detail_vehicule_excel'),


    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
]
