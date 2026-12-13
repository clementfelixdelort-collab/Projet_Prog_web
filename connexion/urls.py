from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('post_creation/', views.post_creation, name='post_creation'),
    path('post/', views.post, name='post'),
    path('post_content/<uuid:post_id>', views.post_content, name='post_content'),
    path('connexion/', views.connexion, name='connexion'),
    path('inscription/', views.inscription, name='inscription'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('admin_bdd/', views.admin_bdd, name='admin_bdd'),
    path('deleteUser/<int:id>/',views.deleteUser,name='deleteUser'),
    path('profil/',views.profil,name='profil')
    path('profile/', views.profile, name='profile'),
    path('modifier_compte/', views.modifier_compte, name='modifier_compte'),
]