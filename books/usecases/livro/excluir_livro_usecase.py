class ExcluirLivroUseCase:
    def set_params(self, params):
        self.params = params
        
        if not self.params.get("id"):
            raise ValueError("ID é obrigatório")
        
        return self
    
    def execute(self):
        from books.models import Livro
        
        livro = Livro.objects.get(id=self.params.get('id'), is_active=True)
        
        livro.is_active = False
        livro.save()
        
        return {'message': 'Livro excluído com sucesso', 'id': livro.id}
