"""
Ejercicio 2.3 - Estado de un objeto (Bermón, pág. 73)
Clase Automovil con métodos get/set, acelerar, desacelerar, frenar,
calcular tiempo de llegada e imprimir.

Ejercicio propuesto (pág. 86):
- Atributo que indica si el vehículo es automático, con get/set e inicializado en el constructor.
- acelerar() genera una multa cada vez que se intenta superar la velocidad máxima.
- Métodos para saber si el vehículo tiene multas y el valor total de multas.

Autor: Emmanuel Giraldo Monsalve
"""
from enum import Enum


class TipoCombustible(Enum):
    GASOLINA = "GASOLINA"
    BIOETANOL = "BIOETANOL"
    DIESEL = "DIESEL"
    BIODIESEL = "BIODIESEL"
    GAS_NATURAL = "GAS_NATURAL"


class TipoAutomovil(Enum):
    CIUDAD = "CIUDAD"
    SUBCOMPACTO = "SUBCOMPACTO"
    COMPACTO = "COMPACTO"
    FAMILIAR = "FAMILIAR"
    EJECUTIVO = "EJECUTIVO"
    SUV = "SUV"


class Color(Enum):
    BLANCO = "BLANCO"
    NEGRO = "NEGRO"
    ROJO = "ROJO"
    NARANJA = "NARANJA"
    AMARILLO = "AMARILLO"
    VERDE = "VERDE"
    AZUL = "AZUL"
    VIOLETA = "VIOLETA"


class Automovil:
    """Define objetos de tipo Automóvil."""

    VALOR_MULTA = 500_000  # valor de cada multa en pesos

    def __init__(self, marca: str, modelo: int, motor: int, tipo_combustible: TipoCombustible,
                 tipo_automovil: TipoAutomovil, numero_puertas: int, cantidad_asientos: int,
                 velocidad_maxima: int, color: Color, es_automatico: bool):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor
        self.tipo_combustible = tipo_combustible
        self.tipo_automovil = tipo_automovil
        self.numero_puertas = numero_puertas
        self.cantidad_asientos = cantidad_asientos
        self.velocidad_maxima = velocidad_maxima
        self.color = color
        self.velocidad_actual = 0
        # Atributos nuevos (ejercicio propuesto)
        self.es_automatico = es_automatico
        self.multas = 0  # cantidad de multas acumuladas

    # ---- Métodos get ----
    def get_marca(self): return self.marca
    def get_modelo(self): return self.modelo
    def get_motor(self): return self.motor
    def get_tipo_combustible(self): return self.tipo_combustible
    def get_tipo_automovil(self): return self.tipo_automovil
    def get_numero_puertas(self): return self.numero_puertas
    def get_cantidad_asientos(self): return self.cantidad_asientos
    def get_velocidad_maxima(self): return self.velocidad_maxima
    def get_color(self): return self.color
    def get_velocidad_actual(self): return self.velocidad_actual
    def get_es_automatico(self): return self.es_automatico

    # ---- Métodos set ----
    def set_marca(self, marca): self.marca = marca
    def set_modelo(self, modelo): self.modelo = modelo
    def set_motor(self, motor): self.motor = motor
    def set_tipo_combustible(self, tipo): self.tipo_combustible = tipo
    def set_tipo_automovil(self, tipo): self.tipo_automovil = tipo
    def set_numero_puertas(self, numero): self.numero_puertas = numero
    def set_cantidad_asientos(self, cantidad): self.cantidad_asientos = cantidad
    def set_velocidad_maxima(self, velocidad): self.velocidad_maxima = velocidad
    def set_color(self, color): self.color = color
    def set_velocidad_actual(self, velocidad): self.velocidad_actual = velocidad
    def set_es_automatico(self, es_automatico): self.es_automatico = es_automatico

    def acelerar(self, incremento: int) -> None:
        if self.velocidad_actual + incremento < self.velocidad_maxima:
            self.velocidad_actual += incremento
        else:
            self.multas += 1  # se genera una multa por intentar superar la máxima
            print("No se puede incrementar a una velocidad superior a la máxima del "
                  f"automóvil. Se generó una multa (total multas: {self.multas}).")

    def desacelerar(self, decremento: int) -> None:
        if self.velocidad_actual - decremento > 0:
            self.velocidad_actual -= decremento
        else:
            print("No se puede decrementar a una velocidad negativa.")

    def frenar(self) -> None:
        self.velocidad_actual = 0

    def calcular_tiempo_llegada(self, distancia: float) -> float:
        """Tiempo en horas = distancia / velocidad actual."""
        if self.velocidad_actual == 0:
            raise ValueError("El automóvil está detenido")
        return distancia / self.velocidad_actual

    # ---- Métodos nuevos (ejercicio propuesto) ----
    def tiene_multas(self) -> bool:
        return self.multas > 0

    def valor_total_multas(self) -> int:
        return self.multas * self.VALOR_MULTA

    def imprimir(self) -> None:
        print(f"Marca = {self.marca}")
        print(f"Modelo = {self.modelo}")
        print(f"Motor = {self.motor}")
        print(f"Tipo de combustible = {self.tipo_combustible.value}")
        print(f"Tipo de automóvil = {self.tipo_automovil.value}")
        print(f"Número de puertas = {self.numero_puertas}")
        print(f"Cantidad de asientos = {self.cantidad_asientos}")
        print(f"Velocidad máxima = {self.velocidad_maxima}")
        print(f"Color = {self.color.value}")
        print(f"Es automático = {self.es_automatico}")


def main():
    auto1 = Automovil("Ford", 2018, 3, TipoCombustible.DIESEL, TipoAutomovil.EJECUTIVO,
                      5, 6, 250, Color.NEGRO, True)
    auto1.imprimir()
    auto1.set_velocidad_actual(100)
    print(f"Velocidad actual = {auto1.get_velocidad_actual()}")
    auto1.acelerar(20)
    print(f"Velocidad actual = {auto1.get_velocidad_actual()}")
    print(f"Tiempo para recorrer 240 km = {auto1.calcular_tiempo_llegada(240)} horas")
    auto1.desacelerar(50)
    print(f"Velocidad actual = {auto1.get_velocidad_actual()}")
    auto1.frenar()
    print(f"Velocidad actual = {auto1.get_velocidad_actual()}")
    auto1.desacelerar(20)
    # Prueba de multas
    auto1.acelerar(300)
    auto1.acelerar(260)
    print(f"¿Tiene multas? {auto1.tiene_multas()}")
    print(f"Valor total de multas = ${auto1.valor_total_multas():,}")


if __name__ == "__main__":
    main()
