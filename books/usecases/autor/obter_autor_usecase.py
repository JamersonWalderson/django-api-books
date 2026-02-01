class ObterAutorUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor
        
        autor = Autor.objects.get(id=self.params.get('id'), is_active=True)
        
        return autor.to_json()
