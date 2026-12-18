# Programa 1: Programación Tradicional
# Gestión de mascotas usando solo variables y funciones (sin clases ni objetos).


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve en una tupla."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Se valida que la edad sea un número entero no negativo
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Debe ingresar un número entero.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada la información registrada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=====================================")


def main():
    """Función principal: registra y luego muestra los datos."""
    print("--- Sistema de gestión de mascotas (Programación Tradicional) ---")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
