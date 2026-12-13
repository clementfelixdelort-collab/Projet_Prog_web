from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Login, User, Post, Commentary

# Register your models here.
admin.site.register(Login, UserAdmin)
admin.site.register(User)
admin.site.register(Post)
admin.site.register(Commentary)