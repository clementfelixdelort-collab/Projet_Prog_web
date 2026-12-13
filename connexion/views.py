from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import user_passes_test


LANGUAGE_CODES = ("fr", "en", "de")


def get_language(request):
    langue = request.session.get("langue", "fr")
    return langue if langue in LANGUAGE_CODES else "fr"


def get_template(request, page):
    return f"connexion/{get_language(request)}/{page}.html"


def render_localized(request, page, context=None):
    context = dict(context or {})
    context["langue"] = get_language(request)
    return render(request, get_template(request, page), context)


def accueil(request):
    if request.method == "POST":
        langue = request.POST.get('langue')
        if langue in LANGUAGE_CODES:
            request.session['langue'] = langue

    return render_localized(request, "index")


def post(request):
    return render_localized(request, "post")


def profil(request):
    return render_localized(request, "profil")

def connexion(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        # Vérification des identifiants
        utilisateur = authenticate(request,username=username,password=password)
        if utilisateur is not None:
            login(request, utilisateur)
            messages.success(request, {
                "fr": "Connexion réussie !",
                "en": "Login successful!",
                "de": "Anmeldung erfolgreich!",
            }[get_language(request)])
            return redirect("accueil")
        else:
            messages.error(request, {
                "fr": "Identifiant ou mot de passe incorrect.",
                "en": "Incorrect username or password.",
                "de": "Falscher Benutzername oder falsches Passwort.",
            }[get_language(request)])
    return render_localized(request, "connexion")


def inscription(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        ConfirmPassword = request.POST.get("ConfirmPassword")
        User = get_user_model()
        existeuser = User.objects.filter(username=username).exists()
        existemail = User.objects.filter(email=email).exists()
        langue = get_language(request)
        if existeuser:
            messages.error(request, {
                "fr": "Ce nom est déjà utilisé.",
                "en": "This username is already taken.",
                "de": "Dieser Benutzername ist bereits vergeben.",
            }[langue])
        elif existemail:
            messages.error(request, {
                "fr": "Cette adresse est déjà utilisée.",
                "en": "This email address is already in use.",
                "de": "Diese E-Mail-Adresse wird bereits verwendet.",
            }[langue])
        elif (ConfirmPassword!=password):
            messages.error(request, {
                "fr": "Les mots de passe ne sont pas identiques.",
                "en": "The passwords do not match.",
                "de": "Die Passwörter stimmen nicht überein.",
            }[langue])
        else:
            User.objects.create_user(
                username=username,
                password=password,
                email=email,
            )
            messages.success(request, {
                "fr": "Inscription réussie.",
                "en": "Registration successful.",
                "de": "Registrierung erfolgreich.",
            }[langue])
            return redirect("accueil")
    return render_localized(request, "inscription")
    
@login_required(login_url='/connexion/')
def forum(request):
    return render_localized(request, "forum")


def deconnexion(request):
    logout(request)
    return redirect("accueil")

def est_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(est_admin)
def admin_bdd(request):
    User = get_user_model()
    utilisateurs = User.objects.all()
    nombre_utilisateurs = utilisateurs.count()

    return render_localized(request, "admin_bdd", {
        'utilisateurs': utilisateurs,
        'nombre_utilisateurs': nombre_utilisateurs,
        'request': request,
    })

@user_passes_test(est_admin)
def deleteUser(request,id):
    if request.method == 'POST':
        utilisateur = get_object_or_404(get_user_model(), id=id)

        if utilisateur != request.user:
            utilisateur.delete()

    return redirect('admin_bdd')

def mon_formulaire(request):

    choix = None

    if request.method == "POST":
        langue = request.POST.get(' langue')
        if  langue == "Français":
            print("Option 1 sélectionnée")

        elif  langue == "English":
            print("Option 2 sélectionnée")

        elif  langue == "Deutch":
            print("Option 3 sélectionnée")

    return render(request, 'mon_formulaire.html', {
        'choix': choix
    })