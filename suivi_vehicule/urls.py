from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect

urlpatterns = [
    # Login avec template personnalisé
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    # Logout et redirection vers login
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='/accounts/login/'), name='logout'),


    # Admin Django
    path('admin/', admin.site.urls),

    # URLs de l'app véhicules
    path('vehicules/', include('vehicules.urls')),

    # Redirection racine vers liste véhicules
    path('', lambda request: redirect('liste_vehicules')),
]
