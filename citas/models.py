from django.db import models

class Paciente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    cedula = models.CharField(max_length=20, unique=True)
    telefono = models.CharField(max_length=20)


class Horario(models.Model):
    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(
        max_length=20,
        choices=[('disponible', 'Disponible'), ('ocupado', 'Ocupado')],
        default="disponible")

class Citas(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE) 
    horario = models.OneToOneField(Horario, on_delete=models.CASCADE)
    motivo = models.CharField(max_length=200)