import uuid
from django.db import models
from django.contrib.auth.models import User as DjangoUser

class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    pseudo = models.CharField(max_length=15)
    email = models.EmailField(unique=True)

    compte = models.OneToOneField(
        DjangoUser,
        on_delete=models.CASCADE,
        related_name="profil",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.pseudo

class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts", null=True, blank=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    publication_date = models.DateTimeField('date published', auto_now_add=True)
    image = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.title

class Commentary(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="commentaries")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="commentaries")