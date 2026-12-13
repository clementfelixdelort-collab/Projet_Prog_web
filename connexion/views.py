from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User as DjangoUser
from django.utils import timezone
from .models import User, Post, Commentary

def accueil(request):
    return render(request, "connexion/index.html")


def post(request):
    posts = Post.objects.select_related('user').order_by('-publication_date')
    return render(request, "connexion/post.html", {'posts': posts})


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
    

@login_required(login_url='connexion')
def post_creation(request):
    if request.method == "POST":
        titre = request.POST.get("titre_post")
        message = request.POST.get("message_post")
        image = request.FILES.get("image")

        profil = request.user.profil

        Post.objects.create(
            user=profil,
            title=titre,
            content=message,
            publication_date=timezone.now(),
            image=image,
        )
    
        return redirect("post")

    return render(request, "connexion/post_creation.html")


def post_content(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('connexion')
    
        contenu = request.POST.get('commentaire')

        if contenu:
            profil, created = User.objects.get_or_create(
                compte=request.user,
                defaults={
                    'pseudo': request.user.username,
                    'email': request.user.email
                }
            )

            Commentary.objects.create(
                content = contenu,
                user=profil,
                post=post
            )
        return redirect('post_content', post_id=post.id)

    commentaires = post.commentaries.select_related('user').order_by('id')

    return render(request, 'connexion/post_content.html', {'post': post, 'commentaires': commentaires})


def admin_bdd(request):
    User = get_user_model()
    utilisateurs = User.objects.all()
    nombre_utilisateurs = utilisateurs.count()

    return render(request, 'connexion/admin_bdd.html', {
        'utilisateurs': utilisateurs,
        'nombre_utilisateurs': nombre_utilisateurs
    })
