


class Biblioteca:
    def __init__(self):
        self.materiales = []  # Lista para almacenar materiales

    def agregar_material(self, material):
        print("Agregando material:", material.descripcion())    
        self.materiales.append(material)

    def mostrar_catalogo(self):
        print("\n CATÁLOGO DE LA BIBLIOTECA ")
        total = 0   
        for m in self.materiales:
            print(f"{m.descripcion()} | ${m.get_precio()}")
            total += m.get_precio()
        print(f" Valor total del catálogo: ${total}")