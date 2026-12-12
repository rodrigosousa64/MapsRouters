from django.db import models

from .base import EventoBase


class TipoFalhaFoto(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    # Ex: "Muito clara", "Com óculos", "Fundo azul", "Mal recortada", "Muito escura"

    def __str__(self):
        return self.nome


class EventoBiometria(EventoBase):
    renach = models.CharField(max_length=20, db_index=True)
    operador_coleta = models.CharField(max_length=100)
    falhas = models.ManyToManyField(TipoFalhaFoto)

    def __str__(self):
        return f"Biometria - {self.renach} ({self.polo})"
