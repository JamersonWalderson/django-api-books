class CriarAutorUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("nome"):
            raise ValueError("Nome é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor
        
        autor = Autor.objects.create(
            nome=self.params.get('nome'),
            biografia=self.params.get('biografia'),
        )
        
        return autor.to_json()
