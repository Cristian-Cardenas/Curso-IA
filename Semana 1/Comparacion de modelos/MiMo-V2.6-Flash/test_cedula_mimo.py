"""Pruebas (pytest) para ``validar_cedula_colombiana``.

Se escriben ANTES de la implementación para observar el fallo (RED) y
luego la pasada (GREEN), según la disciplina test-first.

Los nombres ``test_cedula_mimo.py`` / ``cedula_mimo.py`` son únicos a
propósito: dos archivos ``test_cedula.py`` en carpetas distintas rompen la
colección de pytest desde la raíz del proyecto.
"""

import pytest

from cedula_mimo import validar_cedula_colombiana


@pytest.mark.parametrize(
    "valor",
    [
        "1020304050",       # 10 dígitos: cédula moderna
        "7012345689",       # 10 dígitos con cero interno explícito
        "12345678",         # 8 dígitos: formato clásico
        "1234567",          # 7 dígitos
        "123456",           # 6 dígitos: límite inferior
        "1.020.304.050",    # separadores de miles con puntos
        "1.020.304",        # con puntos y solo 7 dígitos
        "  12345678  ",     # espacios en los extremos
        12345678,           # entrada como int
        123456,             # int en el límite inferior
    ],
    ids=[
        "10_digitos", "10_digitos_cero_interno", "8_digitos", "7_digitos",
        "minimo_6", "con_puntos", "con_puntos_7", "espacios_exteriores",
        "int_8", "int_minimo",
    ],
)
def test_acepta_formatos_validos(valor):
    assert validar_cedula_colombiana(valor) is True


@pytest.mark.parametrize(
    "valor",
    [
        "",                 # cadena vacía
        "   ",              # solo espacios
        "12345",            # 5 dígitos: demasiado corta
        "12345678901",      # 11 dígitos: demasiado larga
        "01234567",         # cero a la izquierda
        "0.123.456",        # con puntos y cero a la izquierda
        "11111111",         # un mismo dígito repetido (relleno)
        "9999999999",       # relleno de 10 dígitos
        "1234567A",         # contiene una letra
        "1234-5678",        # contiene un guion
        "1234 5678",        # espacio interno: no es separador válido
        "١٢٣٤٥٦٧٨",        # dígitos Unicode: trampa de str.isdigit
        "1020304050.",      # punto final: agrupación mal formada
        "1..020.304",       # punto duplicado
        "1.02.304.050",     # grupos que no tienen 3 dígitos
        "12.345.67",        # ultimo grupo de 2 dígitos
        ".",                # solo un punto
        None,               # tipo no soportado
        True,               # bool: subclase de int
        False,              # bool: subclase de int
        12345678.0,         # float
        -12345678,          # entero negativo
        123456789012,       # int de 12 dígitos
        0,                  # int cero
    ],
    ids=[
        "vacio", "solo_espacios", "corta_5", "larga_11",
        "cero_inicial", "puntos_cero_inicial", "repetidos_8", "repetidos_10",
        "letra", "guion", "espacio_interno", "unicode", "punto_final",
        "punto_duplicado", "grupos_mal_formados", "ultimo_grupo_corto",
        "solo_punto", "none", "bool_true", "bool_false", "float",
        "negativo", "int_12", "int_cero",
    ],
)
def test_rechaza_formatos_invalidos(valor):
    assert validar_cedula_colombiana(valor) is False
