from django.contrib import admin
from .models import Profile, Category, Post, Comment

# Register your models here.
@admin.register(Profile, Category, Post, Comment)
class PersonAdmin(admin.ModelAdmin):
    pass