from django.contrib import admin
from .models import Filme

@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'sala', 'horario', 'data_criacao')
    search_fields = ('titulo',)
