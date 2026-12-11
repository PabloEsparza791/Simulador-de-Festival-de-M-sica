class Artista:
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    def presentarse(self):
        print(f"Hola, Soy {self.nombre}, artista de música {self.genero}!!!.")
    def actuar(self):
        pass
    def despedirse(self):
        print(f"Gracias por su apoyo. {self.nombre} se despide del público.")

class Cantante(Artista):
    def __init__(self, nombre, genero, popularidad, cancion_mas_popular):
        super().__init__(nombre, genero, popularidad)
        self.cancion_mas_popular = cancion_mas_popular
    def actuar(self):
        print(f"{self.nombre} canta su éxito {self.cancion_mas_popular} con gran energía.")

class DJ(Artista):
    def __init__(self, nombre, genero, popularidad, estilo):
        super().__init__(nombre, genero, popularidad)
        self.estilo = estilo
    def actuar(self):
        print(f"El DJ {self.nombre} mezcla temas de estilo {self.estilo}, haciendo vibrar al público.")

class Banda(Artista):
    def __init__(self, nombre, genero, popularidad, integrantes):
        super().__init__(nombre, genero, popularidad)
        self.integrantes = integrantes
    def actuar(self):
        print(f"La banda {self.nombre} con {self.integrantes} integrantes toca un poderoso solo de guitarra.")


def iniciar_festival(lista_artistas):
    print("\n----------¡INICIA EL FESTIVAL!----------\n")

    for artista in lista_artistas:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()

        print("\n Fin del evento \n")

    print(" ¡EL EVENTO HA TERMINADO! ")


def main():
    lista_artistas = []

    cantidad = int(input("¿Cuántos artistas se presentarán? "))

    for i in range(cantidad):
        print(f"\nRegistro del artista {i + 1} ")

        tipo = input("Tipo de artista (Cantante, DJ o Banda): ").lower()

        nombre = input("Nombre del artista: ")
        genero = input("Género musical: ")
        popularidad = int(input("Popularidad (1-100): "))

        if tipo == "cantante":
            cancion = input("Canción más popular: ")
            artista = Cantante(
                nombre, genero, popularidad, cancion
            )
        elif tipo == "dj":
            estilo = input("Estilo musical: ")
            
            artista = DJ(
                nombre, genero, popularidad, estilo
            )
        elif tipo == "banda":
            integrantes = int(input("Número de integrantes: "))

            artista = Banda(
                nombre, genero, popularidad, integrantes
            )
        else:
            print("Artista no válido. Intenta Nuevamente.")
            continue

        lista_artistas.append(artista)
        print("Artista registrado correctamente")

    iniciar_festival(lista_artistas)

if __name__ == "__main__":
    main()
