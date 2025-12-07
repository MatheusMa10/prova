from django.db import models

# Create your models here.

class Cliente(models.Model):
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    nome = models.CharField(max_length=255)
    cnpj = models.CharField(max_length=50)
    cep = models.CharField(max_length=30)
    phone = models.CharField(max_length=30)
    endereco = models.CharField(max_length=255)

    def __str__(self) -> str:
        return f'{self.nome}'
    


