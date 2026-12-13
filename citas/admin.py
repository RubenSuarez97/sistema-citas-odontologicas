from django.contrib import admin
from .models import Paciente, Horario, Citas

admin.site.register(Paciente)
admin.site.register(Horario)
admin.site.register(Citas)
