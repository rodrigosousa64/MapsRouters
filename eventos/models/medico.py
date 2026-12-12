from django.db import models

from .base import EventoBase


class EventoMedico(EventoBase):
    MOTIVOS = [
        ("PESSOA_DIFERENTE", "Outra pessoa realizou o exame"),
        ("FOTO_DA_FOTO", "Foto tirada de outra foto/tela"),
        ("BAIXA_SIMILARIDADE", "Divergência visual sem confirmação de fraude"),
        ("OUTRO", "Outro"),
    ]
    # renach = models.CharField(max_length=20, db_index=True)
    # clinica_medica = models.CharField(max_length=150)
    motivo = models.CharField(max_length=25, choices=MOTIVOS)
    status_analise = models.CharField(max_length=20, default="NEGADO")

    def __str__(self):
        return f"{self.motivo} - {self.status_analise}"
