from material import Material


class Revista(Material):   #clase hija  
    def __init__(self, titulo, autor, precio, numeroEdicion):
        super().__init__(titulo, autor, precio)  # Llamada al constructor de la clase padre
        self.numeroEdicion = numeroEdicion
    def descripcion(self):
            
        return f"Revista: {self.titulo}, Autor: {self.autor}, Precio: ${self.get_precio():.2f}, Número de Edición: {self.numeroEdicion}"    