from material import Material       


class Periodico(Material):   #clase hija  
    def __init__(self, titulo, autor, precio, fechaPublicacion):
        super().__init__(titulo, autor, precio)  # Llamada al constructor de la clase padre
        self.fechaPublicacion = fechaPublicacion

    def descripcion(self) -> str:
        return f"Periódico: {self.titulo}, Autor: {self.autor}, Precio: ${self.get_precio():.2f}, Fecha de Publicación: {self.fechaPublicacion}"
    
    
       # def descripcion(self):
        #    descripcion_base = super().descripcion()  # Llamada al método de la clase padre
         #   return f"{descripcion_base}, Fecha de Publicación: {self.fechaPublicacion}"