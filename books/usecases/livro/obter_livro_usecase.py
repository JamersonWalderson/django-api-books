class ObterLivroUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Livro
        
        livro = Livro.objects.select_related('autor').get(
            id=self.params.get('id'),
            is_active=True
        )
        
        return livro.to_json()
