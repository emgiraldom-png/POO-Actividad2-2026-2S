"""
Ejercicio 2.1 - Definición de clases (Bermón, pág. 63)
Clase Persona: nombre, apellidos, número de documento y año de nacimiento.

Ejercicio propuesto (pág. 66):
- Agregar país de nacimiento (str) y género (char 'H' o 'M').
- Inicializarlos en el constructor y mostrarlos en imprimir().

Autor: Emmanuel Giraldo Monsalve
"""


class Persona:
    """Define objetos de tipo Persona."""

    def __init__(self, nombre: str, apellidos: str, numero_documento_identidad: str,
                 ano_nacimiento: int, pais_nacimiento: str, genero: str):
        self.nombre = nombre
        self.apellidos = apellidos
        self.numero_documento_identidad = numero_documento_identidad
        self.ano_nacimiento = ano_nacimiento
        # Atributos nuevos (ejercicio propuesto)
        self.pais_nacimiento = pais_nacimiento
        if genero not in ("H", "M"):
            raise ValueError("El género debe ser 'H' o 'M'")
        self.genero = genero

    def imprimir(self) -> None:
        """Imprime en pantalla los datos de la persona."""
        print(f"Nombre = {self.nombre}")
        print(f"Apellidos = {self.apellidos}")
        print(f"Número de documento de identidad = {self.numero_documento_identidad}")
        print(f"Año de nacimiento = {self.ano_nacimiento}")
        print(f"País de nacimiento = {self.pais_nacimiento}")
        print(f"Género = {self.genero}")
        print()


def main():
    p1 = Persona("Pedro", "Pérez", "1053121010", 1998, "Colombia", "H")
    p2 = Persona("Luisa", "León", "1053223344", 2001, "Perú", "M")
    p1.imprimir()
    p2.imprimir()


if __name__ == "__main__":
    main()
