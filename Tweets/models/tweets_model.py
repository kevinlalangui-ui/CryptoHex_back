from django.conf import settings
from django.db import models


class Tweets(models.Model):
    #preguntar si debemos poner slug field, algo privado?
    contenido = models.CharField(max_length=180,blank=False,null=False,unique=False)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='tweets')
    token = models.CharField(max_length=10,blank=False,null=False,unique=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)#hace cuanto se ha creado , algo de una librería
    tag1 = models.CharField(max_length=10,blank=True,null=True,unique=False,default=None)
    tag2 = models.CharField(max_length=10,blank=True,null=True,unique=False,default=None)
    tag3 = models.CharField(max_length=10,blank=True,null=True,unique=False,default=None)


    class Meta:
        db_table = 'tweets'
        ordering = ['-fecha_creacion']
        verbose_name = '3. Tweets'
        verbose_name_plural = '3. Tweet'

    def __str__(self):
        return f"[{self.token}]"

#no hay que molestarse en hacer save ni delete siempre y cuando se vaya a eliminar/guardar en su totalidad
# no solo algunos campos, porque django ya lo tiene automáticamente








