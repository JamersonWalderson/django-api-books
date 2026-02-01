from django.shortcuts import render, redirect
from django.views import View

from books.usecases.livro.listar_livros_usecase import ListarLivrosUseCase
from books.usecases.livro.criar_livro_usecase import CriarLivroUseCase
from books.usecases.livro.obter_livro_usecase import ObterLivroUseCase
from books.usecases.livro.editar_livro_usecase import EditarLivroUseCase
from books.usecases.livro.excluir_livro_usecase import ExcluirLivroUseCase
from books.usecases.autor.listar_autores_usecase import ListarAutoresUseCase


class LivroListView(View):
    template_name = 'books/livro_list.html'

    def get(self, request):
        usecase = ListarLivrosUseCase().set_params({})
        livros = usecase.execute()
        return render(request, self.template_name, {'livros': livros})


class LivroCriarView(View):
    template_name = 'books/livro_form.html'

    def get(self, request):
        autores_usecase = ListarAutoresUseCase().set_params({})
        autores = autores_usecase.execute()
        return render(request, self.template_name, {'autores': autores})

    def post(self, request):
        try:
            params = {
                'titulo': request.POST.get('titulo'),
                'autor_id': int(request.POST.get('autor_id')),
                'ano_publicacao': int(request.POST.get('ano_publicacao')),
            }
            usecase = CriarLivroUseCase().set_params(params)
            usecase.execute()
            return redirect('livro_list')
        except ValueError as e:
            autores_usecase = ListarAutoresUseCase().set_params({})
            autores = autores_usecase.execute()
            return render(request, self.template_name, {'autores': autores, 'error': str(e)})


class LivroEditarView(View):
    template_name = 'books/livro_form.html'

    def get(self, request, pk):
        livro_usecase = ObterLivroUseCase().set_params({'id': pk})
        livro = livro_usecase.execute()
        
        autores_usecase = ListarAutoresUseCase().set_params({})
        autores = autores_usecase.execute()
        
        return render(request, self.template_name, {'livro': livro, 'autores': autores})

    def post(self, request, pk):
        try:
            params = {
                'id': pk,
                'titulo': request.POST.get('titulo'),
                'autor_id': int(request.POST.get('autor_id')),
                'ano_publicacao': int(request.POST.get('ano_publicacao')),
            }
            usecase = EditarLivroUseCase().set_params(params)
            usecase.execute()
            return redirect('livro_list')
        except ValueError as e:
            livro_usecase = ObterLivroUseCase().set_params({'id': pk})
            livro = livro_usecase.execute()
            
            autores_usecase = ListarAutoresUseCase().set_params({})
            autores = autores_usecase.execute()
            
            return render(request, self.template_name, {'livro': livro, 'autores': autores, 'error': str(e)})


class LivroExcluirView(View):
    template_name = 'books/livro_confirm_delete.html'

    def get(self, request, pk):
        livro_usecase = ObterLivroUseCase().set_params({'id': pk})
        livro = livro_usecase.execute()
        return render(request, self.template_name, {'livro': livro})

    def post(self, request, pk):
        usecase = ExcluirLivroUseCase().set_params({'id': pk})
        usecase.execute()
        return redirect('livro_list')
