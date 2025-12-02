from datetime import date
from django.shortcuts import render
from .models import Familiar


def familiar(request):
    familia_defecto = [
        {"nombre": "Juan", "apellido": "Perez", "edad": 22, "fecha": date(2000, 12, 10)},
        {"nombre": "Romina", "apellido": "Martinez", "edad": 40, "fecha": date(1982, 12, 10)},
        {"nombre": "Martin", "apellido": "Pereira", "edad": 20, "fecha": date(2002, 12, 10)},
    ]

    for familiar_data in familia_defecto:
        Familiar.objects.update_or_create(
            nombre=familiar_data["nombre"],
            apellido=familiar_data["apellido"],
            defaults={
                "edad": familiar_data["edad"],
                "fechaNacimiento": familiar_data["fecha"],
            },
        )

    familiares = Familiar.objects.all().order_by("apellido", "nombre")

    return render(request, "template.html", {"familiares": familiares})
