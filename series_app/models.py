from django.db import models
from django.core.validators import MaxLengthValidator

class Dads_Series(models.Model):
    titulo = models.CharField(max_length=50)
    sinopse = models.TextField(validators=[MaxLengthValidator(500)])
    descricao_usuario = models.TextField(validators=[MaxLengthValidator(200)])
    data_serie = models.IntegerField(blank=True,null=True)
    data_add = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to='series_app/',blank=True,null=True)

    def __str__(self):
        return self.titulo
