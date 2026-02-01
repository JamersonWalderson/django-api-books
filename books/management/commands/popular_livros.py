from django.core.management.base import BaseCommand

from books.usecases.autor.criar_autor_usecase import CriarAutorUseCase
from books.usecases.livro.criar_livro_usecase import CriarLivroUseCase


class Command(BaseCommand):
    help = 'Popula o banco de dados com autores e livros de exemplo'

    def handle(self, *args, **options):
        self.stdout.write('Criando autores...')
        
        autores_data = [
            {'nome': 'Robert C. Martin', 'biografia': 'Autor de Clean Code e Clean Architecture'},
            {'nome': 'Martin Fowler', 'biografia': 'Autor de Refactoring e Patterns of Enterprise Application Architecture'},
            {'nome': 'Eric Evans', 'biografia': 'Autor de Domain-Driven Design'},
        ]
        
        autores_ids = []
        for autor_data in autores_data:
            try:
                usecase = CriarAutorUseCase().set_params(autor_data)
                result = usecase.execute()
                autores_ids.append(result['id'])
                self.stdout.write(self.style.SUCCESS(f"  Autor criado: {result['nome']}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  Erro ao criar autor: {e}"))
        
        self.stdout.write('Criando livros...')
        
        livros_data = [
            {'titulo': 'Clean Code', 'ano_publicacao': 2008, 'autor_id': autores_ids[0] if len(autores_ids) > 0 else 1},
            {'titulo': 'Clean Architecture', 'ano_publicacao': 2017, 'autor_id': autores_ids[0] if len(autores_ids) > 0 else 1},
            {'titulo': 'Refactoring', 'ano_publicacao': 1999, 'autor_id': autores_ids[1] if len(autores_ids) > 1 else 1},
            {'titulo': 'Domain-Driven Design', 'ano_publicacao': 2003, 'autor_id': autores_ids[2] if len(autores_ids) > 2 else 1},
        ]
        
        for livro_data in livros_data:
            try:
                usecase = CriarLivroUseCase().set_params(livro_data)
                result = usecase.execute()
                self.stdout.write(self.style.SUCCESS(f"  Livro criado: {result['titulo']}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  Erro ao criar livro: {e}"))
        
        self.stdout.write(self.style.SUCCESS('Dados populados com sucesso!'))
