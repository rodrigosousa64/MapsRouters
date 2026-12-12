from django.core.exceptions import ValidationError
from django.db import models

from .utils import separar_coordenadas


class Polo(models.Model):
    nome = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    coordendadas = models.CharField(
        max_length=100,
        help_text="Formato: latitude, longitude (ex: -23.550520, -46.633308)",
    )

    def get_lat_lng(self) -> dict[str, float]:
        """Retorna um dicionário {'latitude': float, 'longitude': float}."""
        return separar_coordenadas(self.coordendadas)

    @property
    def latitude(self) -> float:
        return self.get_lat_lng()["latitude"]

    @property
    def longitude(self) -> float:
        return self.get_lat_lng()["longitude"]

    def clean(self):
        super().clean()
        try:
            separar_coordenadas(self.coordendadas)
        except ValueError as exc:
            raise ValidationError({"coordendadas": str(exc)}) from exc

    def __str__(self):
        return self.nome
