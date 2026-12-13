from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Login
from django.apps import apps

def accueil(request):
    return render(request, "connexion/index.html")

def post(request):
    return render(request, "connexion/post.html")

def connexion(request):
    return render(request, "connexion/connexion.html")

def connexion(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        # Vérification des identifiants
        utilisateur = authenticate(request,username=username,password=password)
        if utilisateur is not None:
            login(request, utilisateur)
            messages.success(request,"Connexion réussie !")
            return redirect("accueil")
        else:
            messages.error(request,"Identifiant ou mot de passe incorrect.")
    return render(request, "connexion/connexion.html")

def inscription(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        ConfirmPassword = request.POST.get("ConfirmPassword")
        existemail = Login.objects.filter(email=email).exists()
        existeuser = Login.objects.filter(username=username).exists()
        if existemail:
            print("Cette adresse est déja utilisé")
        elif existeuser:
            print("Ce nom est déja utilisé")
        elif (ConfirmPassword!=password):
            print("Les mots de passes ne sont pas identiques")
        else:
            print("Connexion réussi")
            return redirect("accueil")
    return render(request, "connexion/inscription.html")
    

def admin_bdd(request):
    User = get_user_model()
    utilisateurs = User.objects.all()
    return render(request, 'connexion/admin_bdd.html', {'utilisateurs': utilisateurs})

@login_required

def deconnexion(request):
    logout(request)
    return redirect("connexion")
