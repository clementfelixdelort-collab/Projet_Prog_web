from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

def accueil(request):
    return render(request, "connexion/index.html")

def post(request):
    return render(request, "connexion/post.html")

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
        User = get_user_model()
        existeuser = User.objects.filter(username=username).exists()
        existemail = User.objects.filter(email=email).exists()
        if existeuser:
            messages.error(request,"Ce nom est déja utilisé")
        elif existemail:
            messages.error(request,"Cette adresse est déjà utilisée")
        elif (ConfirmPassword!=password):
            messages.error(request,"Les mots de passes ne sont pas identiques")
        else:
            User.objects.create_user(
                username=username,
                password=password,
                email=email,
            )
            messages.success(request,"Inscription réussie")
            return redirect("accueil")
    return render(request, "connexion/inscription.html")
    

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


def deconnexion(request):
    logout(request)
    return redirect("connexion")


from .models import Profile
from .models import ProfileForm
from django.contrib.auth.decorators import login_required


@login_required(login_url = 'connexion')
def profile(request):
    compte, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=compte)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=compte)
    return render(request, 'connexion/profile.html', {'compte':compte, 'form':form, 'created':created})

@login_required(login_url='connexion')
def modifier_compte(request):

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'connexion/modifier_compte.html', {'form': form})