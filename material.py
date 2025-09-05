

class Material:  #clase padre
    def __init__(self, titulo, autor, __precio):
        self.titulo = titulo
        self.autor = autor 
        self.__precio = __precio  #Privado

    def get_precio(self):  #getter
        return self.__precio
    
    def set_precio(self, nuevo_precio):  #setter
        if nuevo_precio >= 0:
            self.__precio = nuevo_precio
            

    def descripcion(self):  #Polimorfismo
        return f"Título: {self.titulo}, Autor: {self.autor}, Precio: ${self.__precio:.2f}"