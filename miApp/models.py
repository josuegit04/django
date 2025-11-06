from django.db import models

# Create your models here.
class Tarea(models.Model):
    OPCIONES_PALABRAS = [
        ('opcion1', 'Hecho'),
        ('opcion2', 'Por hacer')
    ]
    titulo = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=100)
    fecha_creacion = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=50, choices=OPCIONES_PALABRAS , default='opcion1')
    
    def __str__(self):
        return self.titulo