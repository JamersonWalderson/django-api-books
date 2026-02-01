class ListarLivrosUseCase:
    def set_params(self, params=None):
        self.params = params or {}
        return self
    
    def execute(self):
        from books.models import Livro
        
        queryset = Livro.objects.filter(is_active=True).select_related('autor')
        
        if self.params.get('titulo'):
            queryset = queryset.filter(titulo__icontains=self.params.get('titulo'))
        
        if self.params.get('autor_id'):
            queryset = queryset.filter(autor_id=self.params.get('autor_id'))
        
        return [livro.to_json() for livro in queryset]
