from django.db import models
from uuid import uuid4

# https://docs.djangoproject.com/pt-br/4.0/topics/db/models/
# Create your models here.


class Books(models.Model):
    id_book = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    release_year = models.IntegerField()
    state = models.CharField(max_length=50)
    pages = models.IntegerField()
    publish_company = models.CharField(max_length=255)
    create_at = models.DateField(auto_now_add=True)


class Autor(models.Model):
    nome = models.CharField('Nome', max_length=255)
    biografia = models.TextField('Biografia', blank=True, null=True)
    is_active = models.BooleanField('Ativo', default=True)
    versao = models.PositiveIntegerField('Versão', default=1)
    data_criacao = models.DateTimeField('Data de Criação', auto_now_add=True)
    data_atualizacao = models.DateTimeField('Data de Atualização', auto_now=True)

    def to_json(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'biografia': self.biografia,
            'is_active': self.is_active,
            'versao': self.versao,
            'data_criacao': self.data_criacao.strftime('%d/%m/%Y %H:%M') if self.data_criacao else None,
            'data_atualizacao': self.data_atualizacao.strftime('%d/%m/%Y %H:%M') if self.data_atualizacao else None,
        }

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'
        ordering = ['nome']


class Livro(models.Model):
    titulo = models.CharField('Título', max_length=255)
    ano_publicacao = models.IntegerField('Ano de Publicação')
    autor = models.ForeignKey(
        Autor,
        on_delete=models.PROTECT,
        related_name='livros',
        verbose_name='Autor'
    )
    is_active = models.BooleanField('Ativo', default=True)
    versao = models.PositiveIntegerField('Versão', default=1)
    data_criacao = models.DateTimeField('Data de Criação', auto_now_add=True)
    data_atualizacao = models.DateTimeField('Data de Atualização', auto_now=True)

    def to_json(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'ano_publicacao': self.ano_publicacao,
            'autor': self.autor.to_json() if self.autor else None,
            'autor_id': self.autor_id,
            'is_active': self.is_active,
            'versao': self.versao,
            'data_criacao': self.data_criacao.strftime('%d/%m/%Y %H:%M') if self.data_criacao else None,
            'data_atualizacao': self.data_atualizacao.strftime('%d/%m/%Y %H:%M') if self.data_atualizacao else None,
        }

    def __str__(self):
        return f'{self.titulo} - {self.autor.nome}'

    class Meta:
        verbose_name = 'Livro'
        verbose_name_plural = 'Livros'
        ordering = ['-data_criacao']
