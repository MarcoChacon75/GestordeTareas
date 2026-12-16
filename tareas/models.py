from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Tarea(models.Model):
    
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    
    
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    completada = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.titulo