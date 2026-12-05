
from django.db import models


class Pintor(models.Model):

    nombre = models.CharField(max_length=150)

    nacionalidad = models.CharField(
        max_length=100,
        blank=True
    )

    anio_nacimiento = models.PositiveSmallIntegerField(
        null=True,
        blank=True
    )

    biografia = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.nombre
