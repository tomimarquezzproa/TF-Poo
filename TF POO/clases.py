class Libro:

    def __init__(self, titulo, autor):
        self.__titulo = titulo
        self.__autor = autor
        self.__disponible = True

    def get_titulo(self):
        return self.__titulo

    def get_info(self):
        print("Titulo:", self.__titulo)
        print("Autor:", self.__autor)
        print("Disponible:", self.__disponible)

    def set_prestar(self):
        if self.__disponible == True:
            self.__disponible = False
            print("Libro prestado.")
        else:
            print("Error: el libro ya esta prestado.")

    def set_devolver(self):
        if self.__disponible == False:
            self.__disponible = True
            print("Libro devuelto.")
        else:
            print("Error: el libro ya esta disponible.")


class Biblioteca:

    def __init__(self):
        self.__libros = []

    def set_libro(self, titulo, autor):
        existe = False

        for libro in self.__libros:
            if libro.get_titulo() == titulo:
                existe = True

        if existe == False:
            self.__libros.append(Libro(titulo, autor))
            print("Libro agregado.")
        else:
            print("Error: el libro ya existe.")

    def get_libros(self):
        for libro in self.__libros:
            print("----------------")
            libro.get_info()

    def buscar_libro(self, titulo):
        for libro in self.__libros:
            if libro.get_titulo() == titulo:
                return libro

        return None

    def prestar_libro(self, titulo):
        libro = self.buscar_libro(titulo)

        if libro == None:
            print("El libro no existe.")
        else:
            libro.set_prestar()

    def devolver_libro(self, titulo):
        libro = self.buscar_libro(titulo)

        if libro == None:
            print("El libro no existe.")
        else:
            libro.set_devolver()
