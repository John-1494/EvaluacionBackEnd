from libro import Libro
from revista import Revista
from biblioteca import Biblioteca
from periodico import Periodico

# Crear biblioteca
biblio = Biblioteca()

# Crear materiales
libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", 15000, 417)
revista1 = Revista("Planeta Tierra"," National Geografic", 18000, 5)
periodico1 = Periodico("El País", "Varios", 2000, "2024-10-01")

nuevo_precio = 16000
libro1.set_precio(nuevo_precio)
# Agregarlos al catálogo
biblio.agregar_material(libro1)
biblio.agregar_material(revista1)
biblio.agregar_material(periodico1)

# Mostrar catálogo completo
biblio.mostrar_catalogo()
