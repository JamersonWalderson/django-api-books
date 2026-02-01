from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from books.api.drf.serializers import AutorSerializer, LivroSerializer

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


class AutorViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        params = {}
        nome = request.query_params.get('nome')
        if nome:
            params['nome'] = nome
        
        usecase = ListarAutoresUseCase().set_params(params)
        result = usecase.execute()
        return Response(result)

    def retrieve(self, request, pk=None):
        try:
            usecase = ObterAutorUseCase().set_params({'id': int(pk)})
            result = usecase.execute()
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = AutorSerializer(data=request.data)
        if serializer.is_valid():
            try:
                usecase = CriarAutorUseCase().set_params(serializer.validated_data)
                result = usecase.execute()
                return Response(result, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        serializer = AutorSerializer(data=request.data)
        if serializer.is_valid():
            try:
                params = serializer.validated_data
                params['id'] = int(pk)
                usecase = EditarAutorUseCase().set_params(params)
                result = usecase.execute()
                return Response(result)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        try:
            usecase = ExcluirAutorUseCase().set_params({'id': int(pk)})
            result = usecase.execute()
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)


class LivroViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]

    def list(self, request):
        params = {}
        titulo = request.query_params.get('titulo')
        autor_id = request.query_params.get('autor_id')
        if titulo:
            params['titulo'] = titulo
        if autor_id:
            params['autor_id'] = int(autor_id)
        
        usecase = ListarLivrosUseCase().set_params(params)
        result = usecase.execute()
        return Response(result)

    def retrieve(self, request, pk=None):
        try:
            usecase = ObterLivroUseCase().set_params({'id': int(pk)})
            result = usecase.execute()
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = LivroSerializer(data=request.data)
        if serializer.is_valid():
            try:
                usecase = CriarLivroUseCase().set_params(serializer.validated_data)
                result = usecase.execute()
                return Response(result, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        serializer = LivroSerializer(data=request.data)
        if serializer.is_valid():
            try:
                params = serializer.validated_data
                params['id'] = int(pk)
                usecase = EditarLivroUseCase().set_params(params)
                result = usecase.execute()
                return Response(result)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        try:
            usecase = ExcluirLivroUseCase().set_params({'id': int(pk)})
            result = usecase.execute()
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
