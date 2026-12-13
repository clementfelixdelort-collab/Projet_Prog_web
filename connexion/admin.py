from django.contrib import admin
from .models import User, Post, Commentary

# Register your models here.
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'pseudo', 'email', 'compte')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'publication_date')


@admin.register(Commentary)
class CommentaryAdmin(admin.ModelAdmin):
    list_display = ('id', 'content', 'user', 'post')
from django.contrib.auth.admin import UserAdmin
from .models import Login
from .models import Profile

# Register your models here.
admin.site.register(Login, UserAdmin)

admin.site.register(Profile)
