class EditarAutorUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        if not self.params.get("nome"):
            raise ValueError("Nome é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor
        
        autor = Autor.objects.get(id=self.params.get('id'), is_active=True)
        
        autor.nome = self.params.get('nome')
        autor.biografia = self.params.get('biografia')
        autor.versao += 1
        autor.save()
        
        return autor.to_json()
