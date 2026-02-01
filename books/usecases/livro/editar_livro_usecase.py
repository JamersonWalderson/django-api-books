class EditarLivroUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        if not self.params.get("titulo"):
            raise ValueError("Título é obrigatório")
        if not self.params.get("autor_id"):
            raise ValueError("Autor é obrigatório")
        if not self.params.get("ano_publicacao"):
            raise ValueError("Ano de publicação é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor, Livro
        
        livro = Livro.objects.get(id=self.params.get('id'), is_active=True)
        autor = Autor.objects.get(id=self.params.get('autor_id'), is_active=True)
        
        livro.titulo = self.params.get('titulo')
        livro.ano_publicacao = self.params.get('ano_publicacao')
        livro.autor = autor
        livro.versao += 1
        livro.save()
        
        return livro.to_json()
