from django.db import models

# Create your models here.

from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=150)

    def __str__(self):
        return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

# Cada Clase Python en este archivo será una Tabla en la Base de Datos
class Libro(models.Model):
    # Django asigna un 'id' numérico automático, ¡no lo escribas!
    
    # Definimos los campos como variables de clase con Tipado Estricto del ORM:
    titulo = models.CharField(max_length=200)
    anio = models.IntegerField(verbose_name="Año de publicación")
    categorias = models.ManyToManyField(Categoria)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)

 
    # 🧠 PROPIEDAD DINÁMICA 🧠
    @property
    def antiguedad(self):
        from datetime import datetime
        return datetime.now().year - self.anio

    # Esta función 'dunder' (doble guión bajo) es vital en Django.
    # Decide cómo se llamará el objeto en el panel visual del administrador.
    def __str__(self):
        return f"{self.titulo} ({self.anio}) - ({self.autor.nombre})"