
from django.shortcuts import render, get_object_or_404
from .models import Pintura


def catalogo(request):
    pinturas = Pintura.objects.filter(
        disponible=True
    ).select_related('pintor')

    return render(
        request,
        'app_galeria/catalogo.html',
        {'pinturas': pinturas}
    )


def detalle_pintura(request, pk):
    pintura = get_object_or_404(
        Pintura.objects.select_related('pintor'),
        pk=pk,
        disponible=True
    )

    return render(
        request,
        'app_galeria/detalle_pintura.html',
        {'pintura': pintura}
    )
