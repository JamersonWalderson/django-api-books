from django.test import TestCase

from books.usecases.autor.criar_autor_usecase import CriarAutorUseCase
from books.usecases.autor.listar_autores_usecase import ListarAutoresUseCase
from books.usecases.autor.obter_autor_usecase import ObterAutorUseCase
from books.usecases.autor.editar_autor_usecase import EditarAutorUseCase
from books.usecases.autor.excluir_autor_usecase import ExcluirAutorUseCase

from books.usecases.livro.criar_livro_usecase import CriarLivroUseCase
from books.usecases.livro.listar_livros_usecase import ListarLivrosUseCase
from books.usecases.livro.obter_livro_usecase import ObterLivroUseCase
from books.usecases.livro.editar_livro_usecase import EditarLivroUseCase
from books.usecases.livro.excluir_livro_usecase import ExcluirLivroUseCase


class AutorUseCaseTests(TestCase):
    def test_criar_autor(self):
        params = {'nome': 'Autor Teste', 'biografia': 'Biografia teste'}
        usecase = CriarAutorUseCase().set_params(params)
        result = usecase.execute()
        
        self.assertEqual(result['nome'], 'Autor Teste')
        self.assertEqual(result['biografia'], 'Biografia teste')
        self.assertTrue(result['is_active'])
        self.assertEqual(result['versao'], 1)

    def test_criar_autor_sem_nome_deve_falhar(self):
        params = {'biografia': 'Biografia teste'}
        
        with self.assertRaises(ValueError) as context:
            CriarAutorUseCase().set_params(params)
        
        self.assertEqual(str(context.exception), 'Nome é obrigatório')

    def test_listar_autores(self):
        CriarAutorUseCase().set_params({'nome': 'Autor 1'}).execute()
        CriarAutorUseCase().set_params({'nome': 'Autor 2'}).execute()
        
        usecase = ListarAutoresUseCase().set_params({})
        result = usecase.execute()
        
        self.assertEqual(len(result), 2)

    def test_editar_autor_incrementa_versao(self):
        autor = CriarAutorUseCase().set_params({'nome': 'Autor Original'}).execute()
        
        params = {'id': autor['id'], 'nome': 'Autor Editado', 'biografia': 'Nova bio'}
        usecase = EditarAutorUseCase().set_params(params)
        result = usecase.execute()
        
        self.assertEqual(result['nome'], 'Autor Editado')
        self.assertEqual(result['versao'], 2)

    def test_excluir_autor_soft_delete(self):
        autor = CriarAutorUseCase().set_params({'nome': 'Autor para Excluir'}).execute()
        
        usecase = ExcluirAutorUseCase().set_params({'id': autor['id']})
        result = usecase.execute()
        
        self.assertEqual(result['message'], 'Autor excluído com sucesso')
        
        autores = ListarAutoresUseCase().set_params({}).execute()
        self.assertEqual(len(autores), 0)


class LivroUseCaseTests(TestCase):
    def setUp(self):
        self.autor = CriarAutorUseCase().set_params({'nome': 'Autor Teste'}).execute()

    def test_criar_livro(self):
        params = {
            'titulo': 'Livro Teste',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2024
        }
        usecase = CriarLivroUseCase().set_params(params)
        result = usecase.execute()
        
        self.assertEqual(result['titulo'], 'Livro Teste')
        self.assertEqual(result['ano_publicacao'], 2024)
        self.assertEqual(result['autor']['id'], self.autor['id'])
        self.assertTrue(result['is_active'])
        self.assertEqual(result['versao'], 1)

    def test_criar_livro_sem_titulo_deve_falhar(self):
        params = {'autor_id': self.autor['id'], 'ano_publicacao': 2024}
        
        with self.assertRaises(ValueError) as context:
            CriarLivroUseCase().set_params(params)
        
        self.assertEqual(str(context.exception), 'Título é obrigatório')

    def test_listar_livros(self):
        CriarLivroUseCase().set_params({
            'titulo': 'Livro 1',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2020
        }).execute()
        CriarLivroUseCase().set_params({
            'titulo': 'Livro 2',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2021
        }).execute()
        
        usecase = ListarLivrosUseCase().set_params({})
        result = usecase.execute()
        
        self.assertEqual(len(result), 2)

    def test_editar_livro_incrementa_versao(self):
        livro = CriarLivroUseCase().set_params({
            'titulo': 'Livro Original',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2020
        }).execute()
        
        params = {
            'id': livro['id'],
            'titulo': 'Livro Editado',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2021
        }
        usecase = EditarLivroUseCase().set_params(params)
        result = usecase.execute()
        
        self.assertEqual(result['titulo'], 'Livro Editado')
        self.assertEqual(result['versao'], 2)

    def test_excluir_livro_soft_delete(self):
        livro = CriarLivroUseCase().set_params({
            'titulo': 'Livro para Excluir',
            'autor_id': self.autor['id'],
            'ano_publicacao': 2020
        }).execute()
        
        usecase = ExcluirLivroUseCase().set_params({'id': livro['id']})
        result = usecase.execute()
        
        self.assertEqual(result['message'], 'Livro excluído com sucesso')
        
        livros = ListarLivrosUseCase().set_params({}).execute()
        self.assertEqual(len(livros), 0)
