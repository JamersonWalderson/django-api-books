class ListarAutoresUseCase:
    def set_params(self, params=None):
        self.params = params or {}
        return self
    
    def execute(self):
        from books.models import Autor
        
        queryset = Autor.objects.filter(is_active=True)
        
        if self.params.get('nome'):
            queryset = queryset.filter(nome__icontains=self.params.get('nome'))
        
        return [autor.to_json() for autor in queryset]
