from material import Material



class Libro(Material):  #clase hija
    def __init__(self, titulo, autor, precio, Paginas):
        super().__init__(titulo, autor, precio)  # Llamada al constructor de la clase padre
        self.cantPagina = Paginas

    def descripcion(self):
       return f"Libro: {self.titulo}, Autor: {self.autor}, Precio: ${self.get_precio():.2f}, Páginas: {self.cantPagina}"