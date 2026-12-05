
import pytest
from app_artistas.models import Pintor
from app_galeria.models import Pintura


@pytest.fixture
def pintor(db):
    return Pintor.objects.create(
        nombre='Vincent van Gogh',
        nacionalidad='Neerlandesa',
        anio_nacimiento=1853,
        biografia='Pintor posimpresionista.'
    )


@pytest.fixture
def pintura_disponible(db, pintor):
    return Pintura.objects.create(
        titulo='La noche estrellada',
        pintor=pintor,
        anio='1889',
        tecnica='Óleo sobre lienzo',
        descripcion='Una de sus obras más conocidas.',
        disponible=True
    )


@pytest.fixture
def pintura_no_disponible(db, pintor):
    return Pintura.objects.create(
        titulo='Pintura privada',
        pintor=pintor,
        anio='1890',
        tecnica='Óleo',
        disponible=False
    )
