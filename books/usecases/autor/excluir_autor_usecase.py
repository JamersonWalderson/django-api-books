class ExcluirAutorUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Autor
        
        autor = Autor.objects.get(id=self.params.get('id'), is_active=True)
        
        autor.is_active = False
        autor.save()
        
        return {'message': 'Autor excluído com sucesso', 'id': autor.id}
