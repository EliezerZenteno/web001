from django.db import models

class Noticia(models.Model):
    titulo=models.CharField(max_length=100)
    detalle=models.TextField()
    imagen=models.ImageField(upload_to="proyects",
                             verbose_name="Imagen",)

    def __str__(self):
        return self.titulo