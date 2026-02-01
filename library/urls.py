"""library URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from posixpath import basename
from django.contrib import admin
from django.urls import path, include

from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from books.api import viewsets as booksviewsets
from books.api.drf.viewsets import AutorViewSet, LivroViewSet
from books.api.ninja.routes import api as ninja_api
from books.views.livro_views import (
    LivroListView,
    LivroCriarView,
    LivroEditarView,
    LivroExcluirView,
)

route = routers.DefaultRouter()

route.register(r"books", booksviewsets.BooksViewSet, basename="Books")
route.register(r"drf/autores", AutorViewSet, basename="autores")
route.register(r"drf/livros", LivroViewSet, basename="livros")

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("admin/", admin.site.urls),
    path("api/ninja/", ninja_api.urls),
    path("", include(route.urls)),
    
    path("livros/", LivroListView.as_view(), name='livro_list'),
    path("livros/criar/", LivroCriarView.as_view(), name='livro_criar'),
    path("livros/<int:pk>/editar/", LivroEditarView.as_view(), name='livro_editar'),
    path("livros/<int:pk>/excluir/", LivroExcluirView.as_view(), name='livro_excluir'),
]
