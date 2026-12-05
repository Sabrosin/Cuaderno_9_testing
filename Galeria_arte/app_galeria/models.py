
from django.db import models
from app_artistas.models import Pintor


class Pintura(models.Model):

    titulo = models.CharField(max_length=200)

    pintor = models.ForeignKey(
        Pintor,
        on_delete=models.PROTECT,
        related_name='pinturas'
    )

    anio = models.CharField(
        max_length=30,
        blank=True
    )

    tecnica = models.CharField(
        max_length=150,
        blank=True
    )

    descripcion = models.TextField(
        blank=True
    )

    imagen = models.ImageField(
        upload_to='pinturas/',
        blank=True,
        null=True
    )

    disponible = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.titulo
