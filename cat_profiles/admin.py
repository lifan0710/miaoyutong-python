from django.contrib import admin
from .models import CatProfile, CatBreed, CatColor


@admin.register(CatBreed)
class CatBreedAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    search_fields = ('name',)
    ordering = ('order', 'name')


@admin.register(CatColor)
class CatColorAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    search_fields = ('name',)
    ordering = ('order', 'name')


@admin.register(CatProfile)
class CatProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'breed', 'color', 'gender', 'age', 'user', 'created_at')
    list_filter = ('breed', 'color', 'gender')
    search_fields = ('name',)
