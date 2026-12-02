"""
Ejercicio 2.2 - Atributos con tipos primitivos de datos (Bermón, pág. 66)
Clase Planeta: nombre, satélites, masa, volumen, diámetro, distancia al Sol,
tipo (GASEOSO, TERRESTRE, ENANO) y si es observable a simple vista.
Métodos: imprimir, calcular densidad y determinar si es planeta exterior.

Ejercicio propuesto (pág. 73):
- Agregar el periodo orbital (años) y el periodo de rotación (días).
- Inicializarlos en el constructor y mostrarlos en imprimir().

Autor: Emmanuel Giraldo Monsalve
"""
from enum import Enum


class TipoPlaneta(Enum):
    GASEOSO = "GASEOSO"
    TERRESTRE = "TERRESTRE"
    ENANO = "ENANO"


class Planeta:
    """Define objetos de tipo Planeta."""

    UA_KM = 149_597_870  # Unidad astronómica en km

    def __init__(self, nombre: str = None, cantidad_satelites: int = 0, masa: float = 0,
                 volumen: float = 0, diametro: int = 0, distancia_sol: int = 0,
                 tipo: TipoPlaneta = None, es_observable: bool = False,
                 periodo_orbital: float = 0, periodo_rotacion: float = 0):
        self.nombre = nombre
        self.cantidad_satelites = cantidad_satelites
        self.masa = masa                    # kg
        self.volumen = volumen              # km³
        self.diametro = diametro            # km
        self.distancia_sol = distancia_sol  # km
        self.tipo = tipo
        self.es_observable = es_observable
        # Atributos nuevos (ejercicio propuesto)
        self.periodo_orbital = periodo_orbital    # años
        self.periodo_rotacion = periodo_rotacion  # días

    def imprimir(self) -> None:
        print(f"Nombre del planeta = {self.nombre}")
        print(f"Cantidad de satélites = {self.cantidad_satelites}")
        print(f"Masa del planeta = {self.masa:.4e} kg")
        print(f"Volumen del planeta = {self.volumen:.4e} km³")
        print(f"Diámetro del planeta = {self.diametro} km")
        print(f"Distancia al sol = {self.distancia_sol} km")
        print(f"Tipo de planeta = {self.tipo.value}")
        print(f"Es observable = {self.es_observable}")
        print(f"Periodo orbital = {self.periodo_orbital} años")
        print(f"Periodo de rotación = {self.periodo_rotacion} días")

    def calcular_densidad(self) -> float:
        """Densidad = masa / volumen."""
        return self.masa / self.volumen

    def es_planeta_exterior(self) -> bool:
        """Es exterior si está más allá del cinturón de asteroides (3.4 UA)."""
        limite = self.UA_KM * 3.4
        return self.distancia_sol > limite


def main():
    p1 = Planeta("Tierra", 1, 5.9736e24, 1.08321e12, 12742, 150_000_000,
                 TipoPlaneta.TERRESTRE, True, 1, 1)
    p1.imprimir()
    print(f"Densidad del planeta = {p1.calcular_densidad():.4e} kg/km³")
    print(f"Es planeta exterior = {p1.es_planeta_exterior()}")
    print()
    p2 = Planeta("Júpiter", 79, 1.899e27, 1.4313e15, 139820, 750_000_000,
                 TipoPlaneta.GASEOSO, True, 11.86, 0.41)
    p2.imprimir()
    print(f"Densidad del planeta = {p2.calcular_densidad():.4e} kg/km³")
    print(f"Es planeta exterior = {p2.es_planeta_exterior()}")


if __name__ == "__main__":
    main()
