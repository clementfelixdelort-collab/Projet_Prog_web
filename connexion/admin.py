from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Login
from .models import Profile

# Register your models here.
admin.site.register(Login, UserAdmin)

admin.site.register(Profile)