
import pytest
from django.urls import reverse
from app_galeria.models import Pintura


@pytest.mark.django_db
def test_catalogo_muestra_pinturas_disponibles(
    client,
    pintura_disponible,
    pintura_no_disponible
):
    respuesta = client.get(reverse('catalogo'))

    assert respuesta.status_code == 200
    assert b'La noche estrellada' in respuesta.content
    assert b'Pintura privada' not in respuesta.content


@pytest.mark.django_db
def test_detalle_muestra_informacion_de_pintura(
    client,
    pintura_disponible
):
    respuesta = client.get(
        reverse(
            'detalle_pintura',
            kwargs={'pk': pintura_disponible.pk}
        )
    )

    assert respuesta.status_code == 200
    assert b'La noche estrellada' in respuesta.content
    assert b'Vincent van Gogh' in respuesta.content


@pytest.mark.django_db
def test_detalle_pintura_inexistente_devuelve_404(client):
    respuesta = client.get(
        reverse('detalle_pintura', kwargs={'pk': 9999})
    )

    assert respuesta.status_code == 404


@pytest.mark.django_db
def test_detalle_pintura_no_disponible_devuelve_404(
    client,
    pintura_no_disponible
):
    respuesta = client.get(
        reverse(
            'detalle_pintura',
            kwargs={'pk': pintura_no_disponible.pk}
        )
    )

    assert respuesta.status_code == 404


@pytest.mark.django_db
def test_pinturas_se_guardan_correctamente(pintura_disponible):
    pintura = Pintura.objects.get(
        pk=pintura_disponible.pk
    )

    assert pintura.titulo == 'La noche estrellada'
    assert pintura.pintor.nombre == 'Vincent van Gogh'
    assert pintura.disponible is True

