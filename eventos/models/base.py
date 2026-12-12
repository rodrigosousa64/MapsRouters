from django.contrib.auth import get_user_model
from django.db import models

from polos.models import Polo

User = get_user_model()


class EventoBase(models.Model):
    polo = models.ForeignKey(
        Polo,
        on_delete=models.CASCADE,
        related_name="%(class)s_eventos",
    )
    registrado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True)

    class Meta:
        abstract = True
        ordering = ["-criado_em"]
