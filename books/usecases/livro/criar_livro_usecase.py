class CriarLivroUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("titulo"):
            raise ValueError("Título é obrigatório")
        if not self.params.get("autor_id"):
            raise ValueError("Autor é obrigatório")
        if not self.params.get("ano_publicacao"):
            raise ValueError("Ano de publicação é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor, Livro
        
        autor = Autor.objects.get(id=self.params.get('autor_id'), is_active=True)
        
        livro = Livro.objects.create(
            titulo=self.params.get('titulo'),
            ano_publicacao=self.params.get('ano_publicacao'),
            autor=autor,
        )
        
        return livro.to_json()
