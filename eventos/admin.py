from django.contrib import admin

from .models import EventoBiometria, EventoMedico, TipoFalhaFoto


@admin.register(TipoFalhaFoto)
class TipoFalhaFotoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)


@admin.register(EventoBiometria)
class EventoBiometriaAdmin(admin.ModelAdmin):
    list_display = ("id", "renach", "polo", "operador_coleta", "registrado_por", "criado_em")
    list_filter = ("polo", "falhas", "criado_em")
    search_fields = ("renach", "operador_coleta", "polo__nome")
    filter_horizontal = ("falhas",)


@admin.register(EventoMedico)
class EventoMedicoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "polo",
        "motivo",
        "status_analise",
        "registrado_por",
        "criado_em",
    )
    list_filter = ("polo", "motivo", "status_analise", "criado_em")
    search_fields = ("polo__nome", "observacoes")
