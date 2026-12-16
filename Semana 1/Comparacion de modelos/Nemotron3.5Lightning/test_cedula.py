"""Pruebas parametrizadas para :func:`validar_cedula_colombiana`.

Cobertura:
- Cédulas válidas (str e int, con y sin puntos de miles).
- Límite inferior (6 dígitos) y superior (10 dígitos).
- Cédula que empieza con cero.
- Cédula de un solo dígito repetido.
- Falsos positivos: bool (subclase de int), float, None, negativo.
- Dígitos Unicode que pasa ``isdigit()`` pero falla ``isascii()``.
- Tipos arbitrarios.
"""

import pytest

from cedula import validar_cedula_colombiana


# --- cédulas VÁLIDAS (10 casos) ---

@pytest.mark.parametrize(
    "valor,esperado",
    [
        # str sin puntos, 8 dígitos (rango típico moderno)
        ("12345678", True),
        # str con puntos de miles (formato tradicional)
        ("1.234.567", True),
        # str con un punto solo en miles
        ("12.345.678", True),
        # int de 8 dígitos
        (87654321, True),
        # int de 7 dígitos (dentro del rango 6-10)
        (1234567, True),
        # int de 10 dígitos (límite superior)
        (1234567890, True),
        # str de 6 dígitos (límite inferior)
        ("123456", True),
        # str con puntos y 6 dígitos efectivos
        ("1.234.56", True),
        # int de 9 dígitos (dentro del rango)
        (123456789, True),
        # str limpio de 10 dígitos
        ("9876543210", True),
    ],
    ids=[
        "str-8sin-puntos",
        "str-con-puntos-8",
        "str-punto-separador-8",
        "int-8",
        "int-7",
        "int-10-límite-superior",
        "str-6-límite-inferior",
        "str-punto-6",
        "int-9",
        "str-10-limpio",
    ],
)
def test_cedulas_validas(valor, esperado):
    assert validar_cedula_colombiana(valor) == esperado


# --- cédulas INVÁLIDAS por formato (14 casos) ---

@pytest.mark.parametrize(
    "valor,esperado",
    [
        # empieza con cero
        ("01234567", False),
        ("0", False),
        ("0.123.456", False),
        # un solo dígito repetido
        ("11111111", False),
        ("22222222", False),
        ("99999999", False),
        ("111111", False),
        ("222222", False),
        # longitud fuera de rango
        ("12345", False),       # 5 dígitos < 6
        ("12345678901", False),  # 11 dígitos > 10
        ("123", False),        # 3 dígitos
        # dígitos Unicode (no ASCII)
        ("١٢٣٤٥٦٧", False),    # dígitos árabes-indios
        # tipo bool (subclase de int)
        (True, False),
        (False, False),
        # tipo float
        (12345678.0, False),
        # tipo None
        (None, False),
        # negativo
        (-12345678, False),
        # tipo str arbitrario con letras
        ("abc12345", False),
        ("12345xyz", False),
        # str con espacios internos (no solo puntos)
        ("1 020 304", False),
        # punto final suelto que deja dígitos extras tras limpiar
        ("1020304050.", False),
        # cédula compuesta solo por puntos después de limpiar
        ("...", False),
    ],
    ids=[
        "cero-inicial-str",
        "cero-inicial-unidad",
        "cero-inicial-con-puntos",
        "repetido-8",
        "repetido-8-dig2",
        "repetido-8-dig3",
        "repetido-6",
        "repetido-6-dig2",
        "corta-5",
        "larga-11",
        "corta-3",
        "unicode-árabe",
        "bool-True",
        "bool-False",
        "float",
        "none",
        "negativo",
        "letras-alfabe",
        "letras-final",
        "espacios-internos",
        "punto-final",
        "solo-puntos",
    ],
)
def test_cedulas_invalidas(valor, esperado):
    assert validar_cedula_colombiana(valor) == esperado
