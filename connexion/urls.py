from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('post/', views.post, name='post'),
    path('connexion/', views.connexion, name='connexion'),
    path('inscription/', views.inscription, name='inscription'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('admin_bdd/', views.admin_bdd, name='admin_bdd'),
    path('profile/', views.profile, name='profile'),
    path('modifier_compte/', views.modifier_compte, name='modifier_compte'),
]