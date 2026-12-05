
from django.urls import path
from . import views


urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path(
        'pintura/<int:pk>/',
        views.detalle_pintura,
        name='detalle_pintura'
    ),
]

