from ninja import NinjaAPI, Schema
from typing import Optional, List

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


api = NinjaAPI(urls_namespace='ninja')


class AutorIn(Schema):
    nome: str
    biografia: Optional[str] = None


class AutorOut(Schema):
    id: int
    nome: str
    biografia: Optional[str]
    is_active: bool
    versao: int
    data_criacao: Optional[str]
    data_atualizacao: Optional[str]


class LivroIn(Schema):
    titulo: str
    autor_id: int
    ano_publicacao: int


class LivroOut(Schema):
    id: int
    titulo: str
    ano_publicacao: int
    autor: Optional[AutorOut]
    autor_id: int
    is_active: bool
    versao: int
    data_criacao: Optional[str]
    data_atualizacao: Optional[str]


class MessageOut(Schema):
    message: str
    id: int


class ErrorOut(Schema):
    error: str


@api.get("/autores", response=List[AutorOut], tags=["Autores"])
def listar_autores(request, nome: str = None):
    params = {}
    if nome:
        params['nome'] = nome
    usecase = ListarAutoresUseCase().set_params(params)
    return usecase.execute()


@api.get("/autores/{autor_id}", response={200: AutorOut, 404: ErrorOut}, tags=["Autores"])
def obter_autor(request, autor_id: int):
    try:
        usecase = ObterAutorUseCase().set_params({'id': autor_id})
        return 200, usecase.execute()
    except Exception as e:
        return 404, {'error': str(e)}


@api.post("/autores", response={201: AutorOut, 400: ErrorOut}, tags=["Autores"])
def criar_autor(request, payload: AutorIn):
    try:
        params = payload.dict()
        usecase = CriarAutorUseCase().set_params(params)
        return 201, usecase.execute()
    except ValueError as e:
        return 400, {'error': str(e)}


@api.put("/autores/{autor_id}", response={200: AutorOut, 400: ErrorOut}, tags=["Autores"])
def editar_autor(request, autor_id: int, payload: AutorIn):
    try:
        params = payload.dict()
        params['id'] = autor_id
        usecase = EditarAutorUseCase().set_params(params)
        return 200, usecase.execute()
    except ValueError as e:
        return 400, {'error': str(e)}


@api.delete("/autores/{autor_id}", response={200: MessageOut, 404: ErrorOut}, tags=["Autores"])
def excluir_autor(request, autor_id: int):
    try:
        usecase = ExcluirAutorUseCase().set_params({'id': autor_id})
        return 200, usecase.execute()
    except Exception as e:
        return 404, {'error': str(e)}


@api.get("/livros", response=List[LivroOut], tags=["Livros"])
def listar_livros(request, titulo: str = None, autor_id: int = None):
    params = {}
    if titulo:
        params['titulo'] = titulo
    if autor_id:
        params['autor_id'] = autor_id
    usecase = ListarLivrosUseCase().set_params(params)
    return usecase.execute()


@api.get("/livros/{livro_id}", response={200: LivroOut, 404: ErrorOut}, tags=["Livros"])
def obter_livro(request, livro_id: int):
    try:
        usecase = ObterLivroUseCase().set_params({'id': livro_id})
        return 200, usecase.execute()
    except Exception as e:
        return 404, {'error': str(e)}


@api.post("/livros", response={201: LivroOut, 400: ErrorOut}, tags=["Livros"])
def criar_livro(request, payload: LivroIn):
    try:
        params = payload.dict()
        usecase = CriarLivroUseCase().set_params(params)
        return 201, usecase.execute()
    except ValueError as e:
        return 400, {'error': str(e)}


@api.put("/livros/{livro_id}", response={200: LivroOut, 400: ErrorOut}, tags=["Livros"])
def editar_livro(request, livro_id: int, payload: LivroIn):
    try:
        params = payload.dict()
        params['id'] = livro_id
        usecase = EditarLivroUseCase().set_params(params)
        return 200, usecase.execute()
    except ValueError as e:
        return 400, {'error': str(e)}


@api.delete("/livros/{livro_id}", response={200: MessageOut, 404: ErrorOut}, tags=["Livros"])
def excluir_livro(request, livro_id: int):
    try:
        usecase = ExcluirLivroUseCase().set_params({'id': livro_id})
        return 200, usecase.execute()
    except Exception as e:
        return 404, {'error': str(e)}
