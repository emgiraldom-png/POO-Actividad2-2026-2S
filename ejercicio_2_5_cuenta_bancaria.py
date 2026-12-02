"""
Ejercicio 2.5 - Métodos con parámetros (Bermón, pág. 95)
Clase CuentaBancaria: titular, número, tipo de cuenta (AHORROS o CORRIENTE) y saldo.
Métodos: imprimir, consultar saldo, consignar y retirar.

Ejercicio propuesto (pág. 101):
- Atributo con el porcentaje de interés mensual de la cuenta.
- Método que calcula el nuevo saldo aplicando la tasa de interés.

Autor: Emmanuel Giraldo Monsalve
"""
from enum import Enum


class TipoCuenta(Enum):
    AHORROS = "AHORROS"
    CORRIENTE = "CORRIENTE"


class CuentaBancaria:
    """Define objetos que representan una cuenta bancaria."""

    def __init__(self, nombres_titular: str, apellidos_titular: str, numero_cuenta: int,
                 tipo_cuenta: TipoCuenta, interes_mensual: float):
        self.nombres_titular = nombres_titular
        self.apellidos_titular = apellidos_titular
        self.numero_cuenta = numero_cuenta
        self.tipo_cuenta = tipo_cuenta
        self.saldo = 0.0  # el saldo inicial siempre es cero
        # Atributo nuevo (ejercicio propuesto): porcentaje de interés mensual
        self.interes_mensual = interes_mensual

    def imprimir(self) -> None:
        print(f"Nombres del titular = {self.nombres_titular}")
        print(f"Apellidos del titular = {self.apellidos_titular}")
        print(f"Número de cuenta = {self.numero_cuenta}")
        print(f"Tipo de cuenta = {self.tipo_cuenta.value}")
        print(f"Saldo = ${self.saldo:,.0f}")
        print(f"Interés mensual = {self.interes_mensual}%")

    def consultar_saldo(self) -> None:
        print(f"El saldo actual es = ${self.saldo:,.0f}")

    def consignar(self, valor: float) -> bool:
        if valor > 0:
            self.saldo += valor
            print(f"Se ha consignado ${valor:,.0f} en la cuenta. El nuevo saldo es ${self.saldo:,.0f}")
            return True
        print("El valor a consignar debe ser mayor que cero.")
        return False

    def retirar(self, valor: float) -> bool:
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            print(f"Se ha retirado ${valor:,.0f} en la cuenta. El nuevo saldo es ${self.saldo:,.0f}")
            return True
        print("El valor a retirar debe ser menor que el saldo actual.")
        return False

    # ---- Método nuevo (ejercicio propuesto) ----
    def aplicar_interes(self) -> float:
        """Suma al saldo el interés del mes y devuelve el nuevo saldo."""
        interes = self.saldo * self.interes_mensual / 100
        self.saldo += interes
        print(f"Interés aplicado: ${interes:,.0f}. Nuevo saldo: ${self.saldo:,.0f}")
        return self.saldo


def main():
    cuenta = CuentaBancaria("Pedro", "Pérez", 123456789, TipoCuenta.AHORROS, 1.5)
    cuenta.imprimir()
    cuenta.consignar(200000)
    cuenta.consignar(300000)
    cuenta.retirar(400000)
    cuenta.retirar(200000)
    cuenta.aplicar_interes()
    cuenta.consultar_saldo()


if __name__ == "__main__":
    main()
