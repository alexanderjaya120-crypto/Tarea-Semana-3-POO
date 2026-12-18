# Tarea Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** Diego Alexander Chicaiza Jaya
**Asignatura:** Programación Orientada a Objetos

## Descripción de los programas

Ambos programas resuelven el mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

### `programacion_tradicional/tradicional.py`
Usa solo variables y funciones (sin clases ni objetos). La función `registrar_mascota()` pide los datos por teclado y `mostrar_informacion()` los presenta de forma organizada. Los datos viajan entre funciones como variables sueltas.

Ejecución: `python programacion_tradicional/tradicional.py`

### `programacion_poo/`
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea dos objetos de la clase `Mascota` y ejecuta sus métodos.

Ejecución: `cd programacion_poo && python main.py`

## Reflexión: diferencias encontradas

En la programación tradicional los datos (nombre, especie, edad) y las funciones que los usan están separados; hay que ir pasando las variables de una función a otra, y si se quisieran manejar varias mascotas habría que duplicar variables o usar listas paralelas, lo que vuelve el código más difícil de mantener.

En la programación orientada a objetos, los datos y el comportamiento se agrupan en una sola entidad, la clase `Mascota`. Cada objeto guarda su propia información y sabe mostrarla y hacer su sonido, lo que facilita crear varias mascotas, reutilizar el código y ampliarlo (por ejemplo, agregando nuevos métodos). Además, la abstracción permite usar la clase sin conocer sus detalles internos.

Para un problema tan pequeño el enfoque tradicional es más corto y directo, pero la POO ofrece mejor organización, reutilización y escalabilidad cuando el sistema crece.
