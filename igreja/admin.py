from django.contrib import admin
from .models import ConfiguracaoIgreja, Evento, Membro

@admin.register(Membro)
class MembroAdmin(admin.ModelAdmin):
    list_display = ("numero_registro", "nome", "cpf", "cargo", "sede", "situacao")
    search_fields = ("numero_registro", "nome", "cpf", "cargo", "sede")
    list_filter = ("situacao", "cargo", "sede")

admin.site.register(ConfiguracaoIgreja)
admin.site.register(Evento)
