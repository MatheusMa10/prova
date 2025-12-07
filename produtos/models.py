from typing import Any, Iterable
from django.db import models
import random
import string

# Create your models here.
class Categoria(models.Model):
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    nome = models.CharField(max_length=255)
    slug = models.SlugField(
        unique=True, default='',
        null=False, blank=True, max_length=255
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.nome + random.choice(string.ascii_letters)
        return super().save(*args, **kwargs)
    
    def __str__(self) -> str:
        return f'{self.nome}'


class Produtos(models.Model):
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'

    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    quantidade = models.PositiveIntegerField()
    slug = models.SlugField(
        unique=True, default='',
        null=False, blank=True, max_length=255
    )
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, blank=True, default=None)
    publicado = models.BooleanField(
        default=False,
        help_text=(
            'Este campo precisará estar marcado para o produto ser exibido'
        )
    )
    imagem = models.ImageField(upload_to='produto/%Y/%m/', blank=True, default='')

    def __str__(self) -> str:
        return f'{self.nome}'
    