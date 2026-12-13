from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User as DjangoUser
from .models import User

def accueil(request):
    return render(request, "connexion/index.html")


def post(request):
    return render(request, "connexion/post.html")

def post_creation(request):
    return render(request, "connexion/post_creation.html")

def inscription(request):
    if request.method == "POST":
        pseudo = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        compte = DjangoUser.objects.create_user(
            username=pseudo,
            email=email,
            password=password
        )

        User.objects.create(
            compte=compte,
            pseudo=pseudo,
            email=email,
        )

        login(request, compte)

        messages.success(request,"Inscription réussie")
        return redirect("accueil")

    return render(request, "connexion/inscription.html")


def connexion(request):
    if request.method == "POST":

        pseudo = request.POST.get("username")
        password = request.POST.get("password")

        #On vérifie les identifiants
        compte = authenticate(
            request,
            username=pseudo,
            password=password,
        )

        if compte is not None:
            login(request, compte)
            messages.success(request,"Connexion réussie !")
            return redirect("accueil")
        else:
            messages.error(request,"Identifiant ou mot de passe incorrect.")

    return render(request, "connexion/connexion.html")


def deconnexion(request):
    logout(request)
    return redirect("accueil")
    


def admin_bdd(request):
    User = get_user_model()
    utilisateurs = User.objects.all()
    nombre_utilisateurs = utilisateurs.count()

    return render(request, 'connexion/admin_bdd.html', {
        'utilisateurs': utilisateurs,
        'nombre_utilisateurs': nombre_utilisateurs
    })

@login_required(login_url='/connexion/')
def forum(request):
    return render(request,"connexion/forum.html")
