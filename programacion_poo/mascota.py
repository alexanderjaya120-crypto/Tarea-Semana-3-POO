# Archivo: mascota.py
# Define la clase Mascota (Programación Orientada a Objetos).


class Mascota:
    """Clase que representa una mascota con sus datos básicos."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la clase (se asignan al crear cada objeto)
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota. El usuario de la clase no
        necesita saber cómo se imprime: eso es abstracción."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("=====================================")

    def hacer_sonido(self):
        """Muestra el sonido típico según la especie."""
        sonidos = {
            "perro": "Guau guau",
            "gato": "Miau",
            "pajaro": "Pío pío",
            "pájaro": "Pío pío",
            "vaca": "Muuu",
        }
        sonido = sonidos.get(self.especie.lower(), "Sonido desconocido")
        print(f"{self.nombre} dice: {sonido}")
