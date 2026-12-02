# Universidad Nacional de Colombia - Sede Medellín

## Programación Orientada a Objetos 2026-2S

### Actividad 2 (individual, 20%)

- **Estudiante:** Emmanuel Giraldo Monsalve
- **Docente:** Walter Hugo Arboleda Mazo

Ejercicios 2.1 a 2.5 del libro *Ejercicios de programación orientada a objetos con Java y UML* (Leonardo Bermón Angarita), resueltos en Python e incluyendo la parte propuesta de cada uno.

| Archivo | Ejercicio | Clases |
|---|---|---|
| `ejercicio_2_1_persona.py` | Ejercicio 2.1 — Clase Persona (pág. 63) | `Persona` |
| `ejercicio_2_2_planeta.py` | Ejercicio 2.2 — Clase Planeta (pág. 66) | `Planeta`, `TipoPlaneta` |
| `ejercicio_2_3_automovil.py` | Ejercicio 2.3 — Clase Automóvil (pág. 73) | `Automovil`, `TipoCombustible`, `TipoAutomovil`, `Color` |
| `ejercicio_2_4_figuras.py` | Ejercicio 2.4 — Figuras geométricas (pág. 86) | `PruebaFiguras`, `Circulo`, `Rectangulo`, `Cuadrado`, `TrianguloRectangulo`, `Rombo`, `Trapecio` |
| `ejercicio_2_5_cuenta_bancaria.py` | Ejercicio 2.5 — Clase CuentaBancaria (pág. 95) | `CuentaBancaria`, `TipoCuenta` |

## Cómo ejecutar

```bash
python ejercicio_2_1_persona.py
```

## Diagramas de clases

### Ejercicio 2.1 — Clase Persona (pág. 63)

```mermaid
classDiagram
    class Persona {
        + nombre: str
        + apellidos: str
        + numero_documento_identidad: str
        + ano_nacimiento: int
        + pais_nacimiento: str
        + genero: str
        +Persona(...)
        + imprimir(): None
    }
```

### Ejercicio 2.2 — Clase Planeta (pág. 66)

```mermaid
classDiagram
    class Planeta {
        + UA_KM: int = 149597870
        + nombre: str = None
        + cantidad_satelites: int = 0
        + masa: float = 0
        + volumen: float = 0
        + diametro: int = 0
        + distancia_sol: int = 0
        + es_observable: bool = False
        + periodo_orbital: float = 0
        + periodo_rotacion: float = 0
        +Planeta(...)
        + imprimir(): None
        + calcular_densidad(): float
        + es_planeta_exterior(): bool
    }
    class TipoPlaneta {
        <<enumeration>>
        GASEOSO
        TERRESTRE
        ENANO
    }
    Planeta --> TipoPlaneta : tipo
```

### Ejercicio 2.3 — Clase Automóvil (pág. 73)

```mermaid
classDiagram
    class Automovil {
        + VALOR_MULTA: int = 500000
        + marca: str
        + modelo: int
        + motor: int
        + numero_puertas: int
        + cantidad_asientos: int
        + velocidad_maxima: int
        + velocidad_actual: int = 0
        + es_automatico: bool
        + multas: int = 0
        +Automovil(...)
        +get_set_atributos()
        + acelerar(incremento: int): None
        + desacelerar(decremento: int): None
        + frenar(): None
        + calcular_tiempo_llegada(distancia: float): float
        + tiene_multas(): bool
        + valor_total_multas(): int
        + imprimir(): None
    }
    class TipoCombustible {
        <<enumeration>>
        GASOLINA
        BIOETANOL
        DIESEL
        BIODIESEL
        GAS_NATURAL
    }
    class TipoAutomovil {
        <<enumeration>>
        CIUDAD
        SUBCOMPACTO
        COMPACTO
        FAMILIAR
        EJECUTIVO
        SUV
    }
    class Color {
        <<enumeration>>
        BLANCO
        NEGRO
        ROJO
        NARANJA
        AMARILLO
        VERDE
        AZUL
        VIOLETA
    }
    Automovil --> TipoCombustible : tipo_combustible
    Automovil --> TipoAutomovil : tipo_automovil
    Automovil --> Color : color
```

### Ejercicio 2.4 — Figuras geométricas (pág. 86)

```mermaid
classDiagram
    class PruebaFiguras {
        + main(): None$
    }
    class Circulo {
        + radio: float
        + calcular_area(): float
        + calcular_perimetro(): float
    }
    class Rectangulo {
        + base: float
        + altura: float
        + calcular_area(): float
        + calcular_perimetro(): float
    }
    class Cuadrado {
        + lado: float
        + calcular_area(): float
        + calcular_perimetro(): float
    }
    class TrianguloRectangulo {
        + base: float
        + altura: float
        + calcular_area(): float
        + calcular_perimetro(): float
        + calcular_hipotenusa(): float
        + determinar_tipo_triangulo(): None
    }
    class Rombo {
        + diagonal_mayor: float
        + diagonal_menor: float
        + calcular_lado(): float
        + calcular_area(): float
        + calcular_perimetro(): float
    }
    class Trapecio {
        + base_mayor: float
        + base_menor: float
        + altura: float
        + lado_1: float
        + lado_2: float
        + calcular_area(): float
        + calcular_perimetro(): float
    }
    PruebaFiguras ..> Circulo
    PruebaFiguras ..> Rectangulo
    PruebaFiguras ..> Cuadrado
    PruebaFiguras ..> TrianguloRectangulo
    PruebaFiguras ..> Rombo
    PruebaFiguras ..> Trapecio
```

### Ejercicio 2.5 — Clase CuentaBancaria (pág. 95)

```mermaid
classDiagram
    class CuentaBancaria {
        + nombres_titular: str
        + apellidos_titular: str
        + numero_cuenta: int
        + saldo: float = 0
        + interes_mensual: float
        +CuentaBancaria(...)
        + imprimir(): None
        + consultar_saldo(): None
        + consignar(valor: float): bool
        + retirar(valor: float): bool
        + aplicar_interes(): float
    }
    class TipoCuenta {
        <<enumeration>>
        AHORROS
        CORRIENTE
    }
    CuentaBancaria --> TipoCuenta : tipo_cuenta
```

