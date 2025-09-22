from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Vehicule, Conducteur, Trajet, Entretien,  Carburant, Assurance
from .forms import VehiculeForm, ConducteurForm, TrajetForm, EntretienForm, CarburantForm, AssuranceForm
import openpyxl
from django.utils import timezone
from datetime import datetime, timedelta, date
from django.shortcuts import render
from django.db.models import Sum, Avg
from django.core.paginator import Paginator

# ----------------------
# VÉHICULES
# ----------------------

def liste_vehicules(request):
    vehicules_list = Vehicule.objects.all().order_by('id')
    paginator = Paginator(vehicules_list, 5)  # 5 véhicules par page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'vehicules/liste_vehicules.html', {'page_obj': page_obj})

def ajouter_vehicule(request):
    if request.method == 'POST':
        form = VehiculeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_vehicules')
    else:
        form = VehiculeForm()
    return render(request, 'vehicules/ajouter_vehicule.html', {'form': form})

 
def vehicule_detail(request, pk):
    vehicule = get_object_or_404(Vehicule, pk=pk)

    # Données liées
    entretiens = Entretien.objects.filter(vehicule=vehicule)
    carburants = Carburant.objects.filter(vehicule=vehicule)
    assurances = Assurance.objects.filter(vehicule=vehicule) 

    # Totaux
    total_entretien = entretiens.aggregate(Sum("cout"))["cout__sum"] or 0
    total_carburant = carburants.aggregate(Sum("montant"))["montant__sum"] or 0
    total_assurance = assurances.aggregate(Sum("cout"))["cout__sum"] or 0 
    total_global = total_entretien + total_carburant + total_assurance 
    

    context = {
        "vehicule": vehicule,
        "entretiens": entretiens,
        "carburants": carburants,
        "assurances": assurances,
        "total_entretien": total_entretien,
        "total_carburant": total_carburant,
        "total_assurance": total_assurance,
        "total_global": total_global,
    }
    return render(request, "vehicules/detail_vehicule.html", context)

def modifier_vehicule(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, pk=vehicule_id)
    if request.method == 'POST':
        form = VehiculeForm(request.POST, instance=vehicule)
        if form.is_valid():
            form.save()
            return redirect('liste_vehicules')
    else:
        form = VehiculeForm(instance=vehicule)
    return render(request, 'vehicules/modifier_vehicule.html', {'form': form})

def supprimer_vehicule(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, pk=vehicule_id)
    vehicule.delete()
    return redirect('liste_vehicules')

# ----------------------
# CONDUCTEURS
# ----------------------
def liste_conducteurs(request):
    conducteurs_list = Conducteur.objects.all().order_by('id')
    paginator = Paginator(conducteurs_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'vehicules/liste_conducteurs.html', {'page_obj': page_obj})

def ajouter_conducteur(request):
    if request.method == 'POST':
        form = ConducteurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_conducteurs')
    else:
        form = ConducteurForm()
    return render(request, 'vehicules/ajouter_conducteur.html', {'form': form})

def modifier_conducteur(request, conducteur_id):
    conducteur = get_object_or_404(Conducteur, pk=conducteur_id)
    if request.method == 'POST':
        form = ConducteurForm(request.POST, instance=conducteur)
        if form.is_valid():
            form.save()
            return redirect('liste_conducteurs')
    else:
        form = ConducteurForm(instance=conducteur)
    return render(request, 'vehicules/modifier_conducteur.html', {'form': form})

def supprimer_conducteur(request, conducteur_id):
    conducteur = get_object_or_404(Conducteur, pk=conducteur_id)
    conducteur.delete()
    return redirect('liste_conducteurs')

# ----------------------
# TRAJETS
# ----------------------

def liste_trajets(request):
    trajets_list = Trajet.objects.all().order_by('id')
    paginator = Paginator(trajets_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'vehicules/liste_trajets.html', {'page_obj': page_obj})


def ajouter_trajet(request):
    if request.method == 'POST':
        form = TrajetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_trajets')
    else:
        form = TrajetForm()
    return render(request, 'vehicules/ajouter_trajet.html', {'form': form})

def modifier_trajet(request, trajet_id):
    trajet = get_object_or_404(Trajet, pk=trajet_id)
    if request.method == 'POST':
        form = TrajetForm(request.POST, instance=trajet)
        if form.is_valid():
            form.save()
            return redirect('liste_trajets')
    else:
        form = TrajetForm(instance=trajet)
    return render(request, 'vehicules/modifier_trajet.html', {'form': form})

def supprimer_trajet(request, trajet_id):
    trajet = get_object_or_404(Trajet, pk=trajet_id)
    trajet.delete()
    return redirect('liste_trajets')

# ----------------------
# ENTRETIENS
# ----------------------
def ajouter_entretien(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, pk=vehicule_id)
    if request.method == "POST":
        form = EntretienForm(request.POST)
        if form.is_valid():
            entretien = form.save(commit=False)
            entretien.vehicule = vehicule
            entretien.save()
            return redirect('detail_vehicule', pk=vehicule.pk)
    else:
        form = EntretienForm()
    return render(request, 'vehicules/entretien_form.html', {'form': form, 'vehicule': vehicule})

def modifier_entretien(request, entretien_id):
    entretien = get_object_or_404(Entretien, pk=entretien_id)
    if request.method == 'POST':
        form = EntretienForm(request.POST, instance=entretien)
        if form.is_valid():
            form.save()
            return redirect('detail_vehicule', pk=entretien.vehicule.id)  # ← corrigé
    else:
        form = EntretienForm(instance=entretien)
    return render(request, 'vehicules/modifier_entretien.html', {'form': form, 'vehicule': entretien.vehicule})

def supprimer_entretien(request, entretien_id):
    entretien = get_object_or_404(Entretien, pk=entretien_id)
    vehicule_id = entretien.vehicule.id
    entretien.delete()
    return redirect('detail_vehicule', vehicule_id=vehicule_id)

 
def ajouter_carburant(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, pk=vehicule_id)
    
    if request.method == 'POST':
        form = CarburantForm(request.POST)
        if form.is_valid():
            carburant = form.save(commit=False)
            carburant.vehicule = vehicule
            carburant.save()
            return redirect('detail_vehicule', pk=vehicule.id)  # correspond à urls.py
    else:
        form = CarburantForm()
    
    return render(request, 'vehicules/ajouter_carburant.html', {'form': form, 'vehicule': vehicule})


def modifier_carburant(request, carburant_id):
    carburant = get_object_or_404(Carburant, pk=carburant_id)
    vehicule = carburant.vehicule

    if request.method == 'POST':
        form = CarburantForm(request.POST, instance=carburant)
        if form.is_valid():
            form.save()
            return redirect('detail_vehicule', pk=vehicule.id)
    else:
        form = CarburantForm(instance=carburant)

    return render(request, 'vehicules/modifier_carburant.html', {'form': form, 'vehicule': vehicule})

def ajouter_assurance(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, id=vehicule_id)
    if request.method == 'POST':
        form = AssuranceForm(request.POST)
        if form.is_valid():
            assurance = form.save(commit=False)
            assurance.vehicule = vehicule
            assurance.save()
            return redirect('detail_vehicule', pk=vehicule.id)
    else:
        form = AssuranceForm()
    return render(request, 'vehicules/ajouter_assurance.html', {'form': form, 'vehicule': vehicule, 'titre': 'Ajouter'})

def modifier_assurance(request, assurance_id):
    assurance = get_object_or_404(Assurance, id=assurance_id)
    if request.method == 'POST':
        form = AssuranceForm(request.POST, instance=assurance)
        if form.is_valid():
            form.save()
            return redirect('detail_vehicule', pk=assurance.vehicule.id)
    else:
        form = AssuranceForm(instance=assurance)
    return render(request, 'vehicules/ajouter_assurance.html', {'form': form, 'vehicule': assurance.vehicule, 'titre': 'Modifier'})

def supprimer_assurance(request, assurance_id):
    assurance = get_object_or_404(Assurance, id=assurance_id)
    vehicule_id = assurance.vehicule.id
    assurance.delete()
    return redirect('detail_vehicule', pk=vehicule_id)


# ----------------------
# EXPORT EXCEL
# ----------------------
def exporter_vehicules_excel(request):
    vehicules = Vehicule.objects.all()
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = 'Véhicules'
    headers = ['Marque', 'Modèle', 'Immatriculation', 'Type', 'Date mise en service', 'Kilométrage', 'Actif']
    sheet.append(headers)
    for v in vehicules:
        sheet.append([
            v.marque,
            v.modele,
            v.immatriculation,
            v.type_vehicule,
            v.date_mise_en_service.strftime('%Y-%m-%d') if v.date_mise_en_service else '',
            v.kilometrage,
            'Oui' if v.actif else 'Non'
        ])
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=vehicules.xlsx'
    workbook.save(response)
    return response


def exporter_conducteurs_excel(request):
    conducteurs = Conducteur.objects.all()
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = 'Conducteurs'

    headers = ['Nom', 'Prénom', 'Téléphone', 'Email', 'Permis', 'Date Embauche']
    sheet.append(headers)

    for c in conducteurs:
        sheet.append([
            c.nom,
            c.prenom,
            c.telephone,
            c.email,
            c.numero_permis,
            c.date_embauche.strftime('%Y-%m-%d') if c.date_embauche else ''
        ])

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=conducteurs.xlsx'
    workbook.save(response)
    return response
 
def exporter_entretiens_excel(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, id=vehicule_id)
    entretiens = Entretien.objects.filter(vehicule=vehicule)

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = f'Entretiens {vehicule.immatriculation}'

    headers = ['Date', 'Type entretien', 'Coût', 'Kilométrage']
    sheet.append(headers)

    for e in entretiens:
        sheet.append([
            e.date.strftime('%Y-%m-%d') if e.date else '',
            e.type_entretien,
            e.cout,
            e.kilometrage,
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=entretiens_{vehicule.immatriculation}.xlsx'
    workbook.save(response)
    return response


def exporter_carburants_excel(request):
    carburants = Carburant.objects.all()
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = 'Carburants'

    headers = ['Véhicule', 'Date', 'Quantité (L)', 'Prix total', 'Station']
    sheet.append(headers)

    for c in carburants:
        sheet.append([
            str(c.vehicule),
            c.date.strftime('%Y-%m-%d') if c.date else '',
            c.quantite,
            c.prix_total,
            c.station
        ])

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=carburants.xlsx'
    workbook.save(response)
    return response

 
def exporter_trajets_excel(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, id=vehicule_id)
    trajets = Trajet.objects.filter(vehicule=vehicule)

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = f'Trajets {vehicule.immatriculation}'

    headers = ['Date départ', 'Lieu départ', 'Lieu arrivée', 'Distance (km)', 'Conducteur']
    sheet.append(headers)

    for t in trajets:
        sheet.append([
            t.date_depart.strftime('%Y-%m-%d %H:%M') if t.date_depart else '',
            t.lieu_depart,
            t.lieu_arrivee,
            t.distance,
            str(t.conducteur) if t.conducteur else '',
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=trajets_{vehicule.immatriculation}.xlsx'
    workbook.save(response)
    return response

# ----------------------
# DASHBOARD
# ----------------------
def dashboard(request):
    today = date.today()

    # Totaux globaux
    vehicules = Vehicule.objects.all()
    trajets = Trajet.objects.all()
    entretiens = Entretien.objects.all()
    carburants = Carburant.objects.all()

    total_vehicules = vehicules.count()
    kilometrage_total = vehicules.aggregate(Sum('kilometrage'))['kilometrage__sum'] or 0
    moyenne_kilometrage = round(kilometrage_total / total_vehicules, 2) if total_vehicules else 0
    cout_total_entretien = entretiens.aggregate(Sum('cout'))['cout__sum'] or 0
    cout_total_carburant = carburants.aggregate(Sum('montant'))['montant__sum'] or 0
    cout_total_global = cout_total_entretien + cout_total_carburant
    nombre_total_trajets = trajets.count()
    distance_totale = trajets.aggregate(Sum('distance_km'))['distance_km__sum'] or 0

    # Totaux par véhicule
    vehicules_data = []
    for v in vehicules:
        total_entretien = v.entretiens.aggregate(Sum('cout'))['cout__sum'] or 0
        total_carburant = v.carburants.aggregate(Sum('montant'))['montant__sum'] or 0
        total_global = total_entretien + total_carburant
        vehicules_data.append({
            'vehicule': v,
            'entretien': total_entretien,
            'carburant': total_carburant,
            'total': total_global
        })

    # Graphique évolution coût 12 derniers mois
    labels_mois = []
    cout_entretien_par_mois = []
    cout_carburant_par_mois = []
    distance_par_mois = []

    for i in range(11, -1, -1):
        debut_mois = (today.replace(day=1) - timedelta(days=30*i)).replace(day=1)
        fin_mois = (debut_mois.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
        labels_mois.append(debut_mois.strftime("%b %Y"))

        cout_mois_entretien = entretiens.filter(date__gte=debut_mois, date__lte=fin_mois).aggregate(Sum('cout'))['cout__sum'] or 0
        cout_mois_carburant = carburants.filter(date__gte=debut_mois, date__lte=fin_mois).aggregate(Sum('montant'))['montant__sum'] or 0

        cout_entretien_par_mois.append(cout_mois_entretien)
        cout_carburant_par_mois.append(cout_mois_carburant)

        distance_mois = trajets.filter(date_depart__gte=debut_mois, date_depart__lte=fin_mois).aggregate(Sum('distance_km'))['distance_km__sum'] or 0
        distance_par_mois.append(distance_mois)

    # Alertes
    assurance_a_renouveler = Assurance.objects.filter(date_fin__lte=today + timedelta(days=30))
    prochain_entretien = Entretien.objects.filter(date__gte=today).order_by('date').first()

    context = {
        'total_vehicules': total_vehicules,
        'kilometrage_total': kilometrage_total,
        'moyenne_kilometrage': moyenne_kilometrage,
        'cout_total_entretien': cout_total_entretien,
        'cout_total_carburant': cout_total_carburant,
        'cout_total_global': cout_total_global,
        'nombre_total_trajets': nombre_total_trajets,
        'distance_totale': distance_totale,
        'vehicules_data': vehicules_data,
        'labels_mois': labels_mois,
        'cout_entretien_par_mois': cout_entretien_par_mois,
        'cout_carburant_par_mois': cout_carburant_par_mois,
        'assurance_a_renouveler': assurance_a_renouveler,
        'prochain_entretien': prochain_entretien
    }

    return render(request, 'vehicules/dashboard.html', context)
# ------------------------
# EXPORT GLOBAL DETAIL VEHICULE
def exporter_detail_vehicule_excel(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, id=vehicule_id)
    entretiens = Entretien.objects.filter(vehicule=vehicule)
    carburants = Carburant.objects.filter(vehicule=vehicule)
    assurances = Assurance.objects.filter(vehicule=vehicule)

    workbook = openpyxl.Workbook()

    # Onglet Véhicule
    sheet1 = workbook.active
    sheet1.title = 'Véhicule'
    sheet1.append(['Champ', 'Valeur'])
    sheet1.append(['Marque', vehicule.marque])
    sheet1.append(['Modèle', vehicule.modele])
    sheet1.append(['Immatriculation', vehicule.immatriculation])
    sheet1.append(['Type', vehicule.type_vehicule])
    sheet1.append(['Date mise en service', vehicule.date_mise_en_service.strftime('%Y-%m-%d') if vehicule.date_mise_en_service else ''])
    sheet1.append(['Kilométrage', vehicule.kilometrage])
    sheet1.append(['Actif', 'Oui' if vehicule.actif else 'Non'])

    # Onglet Entretiens
    sheet2 = workbook.create_sheet(title='Entretiens')
    sheet2.append(['Date', 'Type entretien', 'Coût', 'Kilométrage'])
    if entretiens.exists():
        for e in entretiens:
            sheet2.append([
                e.date.strftime('%Y-%m-%d') if e.date else '',
                e.type_entretien,
                e.cout,
                e.kilometrage
            ])
    else:
        sheet2.append(["Aucun entretien enregistré"])

    # Onglet Carburants
    sheet3 = workbook.create_sheet(title='Carburants')
    sheet3.append(['Date', 'Montant', 'Litres', 'Prix/Litre'])
    if carburants.exists():
        for c in carburants:
            sheet3.append([
                c.date.strftime('%Y-%m-%d') if c.date else '',
                c.montant,
                c.litres,
                c.prix_litre
            ])
    else:
        sheet3.append(["Aucune donnée carburant enregistrée"])

    # Onglet Assurances
    sheet4 = workbook.create_sheet(title='Assurances')
    sheet4.append(['Compagnie', 'Date début', 'Date fin', 'Coût'])
    if assurances.exists():
        for a in assurances:
            sheet4.append([
                a.compagnie,
                a.date_debut.strftime('%Y-%m-%d') if a.date_debut else '',
                a.date_fin.strftime('%Y-%m-%d') if a.date_fin else '',
                a.cout
            ])
    else:
        sheet4.append(["Aucune assurance enregistrée"])

    # Response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=detail_{vehicule.immatriculation}.xlsx'
    workbook.save(response)
    return response


def ajouter_carburant(request, vehicule_id):
    vehicule = get_object_or_404(Vehicule, pk=vehicule_id)
    if request.method == 'POST':
        form = CarburantForm(request.POST)
        if form.is_valid():
            carburant = form.save(commit=False)
            carburant.vehicule = vehicule
            carburant.save()
            return redirect('detail_vehicule', pk=vehicule.id)
    else:
        form = CarburantForm()
    return render(request, 'vehicules/ajouter_carburant.html', {'form': form, 'vehicule': vehicule, 'titre': 'Ajouter'})

def modifier_carburant(request, carburant_id):
    carburant = get_object_or_404(Carburant, id=carburant_id)
    if request.method == 'POST':
        form = CarburantForm(request.POST, instance=carburant)
        if form.is_valid():
            form.save()
            return redirect('detail_vehicule', pk=carburant.vehicule.id)
    else:
        form = CarburantForm(instance=carburant)
    return render(request, 'vehicules/ajouter_carburant.html', {'form': form, 'vehicule': carburant.vehicule, 'titre': 'Modifier'})

def supprimer_carburant(request, carburant_id):
    carburant = get_object_or_404(Carburant, id=carburant_id)
    vehicule_id = carburant.vehicule.id
    carburant.delete()
    return redirect('detail_vehicule', pk=vehicule_id)
