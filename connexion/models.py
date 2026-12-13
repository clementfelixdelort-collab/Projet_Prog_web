from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django import forms
import uuid

class Login(AbstractUser):

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class Profile(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='user')
    photo = models.ImageField(upload_to='media', null=True, blank=True)
    desc = models.TextField()

    def __str__(self):
        return f'Compte de {self.user.username}'

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['photo', 'desc']
        widgets = {
            'desc': forms.Textarea(
                attrs={
                    'rows': 5,
                    'cols': 40,
                }
            ),
        }