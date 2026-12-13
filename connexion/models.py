from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
import uuid

class Login(AbstractUser):

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class User(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='compte')
    photo = models.ImageField(upload_to='media', null=True, blank=True)
    desc = models.TextField()

    def __str__(self):
        return f'Compte de {self.user.username}'