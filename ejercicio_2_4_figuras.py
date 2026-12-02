"""
Ejercicio 2.4 - Métodos con y sin valores de retorno (Bermón, pág. 86)
Clases Circulo, Rectangulo, Cuadrado y TrianguloRectangulo con área y perímetro.
El triángulo rectángulo además calcula su hipotenusa y su tipo.

Ejercicio propuesto (pág. 95):
- Agregar la clase Rombo con área y perímetro.
- Agregar la clase Trapecio con área y perímetro.

Autor: Emmanuel Giraldo Monsalve
"""
import math


class Circulo:
    def __init__(self, radio: float):
        self.radio = radio

    def calcular_area(self) -> float:
        return math.pi * math.pow(self.radio, 2)

    def calcular_perimetro(self) -> float:
        return 2 * math.pi * self.radio


class Rectangulo:
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura

    def calcular_perimetro(self) -> float:
        return 2 * self.base + 2 * self.altura


class Cuadrado:
    def __init__(self, lado: float):
        self.lado = lado

    def calcular_area(self) -> float:
        return self.lado * self.lado

    def calcular_perimetro(self) -> float:
        return 4 * self.lado


class TrianguloRectangulo:
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura / 2

    def calcular_perimetro(self) -> float:
        return self.base + self.altura + self.calcular_hipotenusa()

    def calcular_hipotenusa(self) -> float:
        return math.pow(self.base ** 2 + self.altura ** 2, 0.5)

    def determinar_tipo_triangulo(self) -> None:
        h = self.calcular_hipotenusa()
        if self.base == self.altura == h:
            print("Es un triángulo equilátero")
        elif self.base != self.altura and self.base != h and self.altura != h:
            print("Es un triángulo escaleno")
        else:
            print("Es un triángulo isósceles")


# ---- Clases nuevas (ejercicio propuesto) ----
class Rombo:
    """Rombo definido por sus dos diagonales."""

    def __init__(self, diagonal_mayor: float, diagonal_menor: float):
        self.diagonal_mayor = diagonal_mayor
        self.diagonal_menor = diagonal_menor

    def calcular_lado(self) -> float:
        # Las diagonales se cortan a la mitad formando triángulos rectángulos
        return math.sqrt((self.diagonal_mayor / 2) ** 2 + (self.diagonal_menor / 2) ** 2)

    def calcular_area(self) -> float:
        return self.diagonal_mayor * self.diagonal_menor / 2

    def calcular_perimetro(self) -> float:
        return 4 * self.calcular_lado()


class Trapecio:
    """Trapecio definido por sus bases, su altura y sus dos lados no paralelos."""

    def __init__(self, base_mayor: float, base_menor: float, altura: float,
                 lado_1: float, lado_2: float):
        self.base_mayor = base_mayor
        self.base_menor = base_menor
        self.altura = altura
        self.lado_1 = lado_1
        self.lado_2 = lado_2

    def calcular_area(self) -> float:
        return (self.base_mayor + self.base_menor) * self.altura / 2

    def calcular_perimetro(self) -> float:
        return self.base_mayor + self.base_menor + self.lado_1 + self.lado_2


class PruebaFiguras:
    """Clase de prueba con el método main."""

    @staticmethod
    def main():
        figura1 = Circulo(2)
        figura2 = Rectangulo(1, 2)
        figura3 = Cuadrado(3)
        figura4 = TrianguloRectangulo(3, 5)
        figura5 = Rombo(8, 6)
        figura6 = Trapecio(10, 6, 4, 5, 5)

        for nombre, figura in [("círculo", figura1), ("rectángulo", figura2),
                               ("cuadrado", figura3), ("triángulo", figura4),
                               ("rombo", figura5), ("trapecio", figura6)]:
            print(f"El área del {nombre} es = {figura.calcular_area():.2f}")
            print(f"El perímetro del {nombre} es = {figura.calcular_perimetro():.2f}")
            if isinstance(figura, TrianguloRectangulo):
                print(f"La hipotenusa del triángulo es = {figura.calcular_hipotenusa():.2f}")
                figura.determinar_tipo_triangulo()
            print()


if __name__ == "__main__":
    PruebaFiguras.main()
