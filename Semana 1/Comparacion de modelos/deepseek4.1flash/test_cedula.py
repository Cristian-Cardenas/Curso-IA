import pytest

from cedula import validar_cedula_colombiana


@pytest.mark.parametrize(
    "valor",
    [
        "1020304050",       # 10 dígitos (cédula moderna)
        "12345678",         # 8 dígitos (cédula antigua)
        "123456",           # límite inferior permitido
        "1.020.304.050",    # separador de miles con puntos
        "  12345678  ",     # espacios exteriores
        12345678,           # entrada como int
    ],
    ids=["10_digitos", "8_digitos", "minimo", "con_puntos", "con_espacios", "int"],
)
def test_acepta_formatos_validos(valor):
    assert validar_cedula_colombiana(valor) is True


@pytest.mark.parametrize(
    "valor",
    [
        "",                 # vacío
        "12345",            # demasiado corta (5)
        "12345678901",      # demasiado larga (11)
        "01234567",         # cero a la izquierda
        "11111111",         # todos los dígitos iguales
        "1234567A",         # contiene una letra
        "1234-5678",        # contiene un guion
        "١٢٣٤٥٦٧٨",        # dígitos Unicode (trampa de str.isdigit)
        None,               # tipo no soportado
        True,               # bool: es subclase de int
        False,
        12345678.0,         # float
        -12345678,          # entero negativo
    ],
    ids=[
        "vacio", "corta", "larga", "cero_inicial", "repetidos",
        "letra", "guion", "unicode", "none", "bool_true",
        "bool_false", "float", "negativo",
    ],
)
def test_rechaza_formatos_invalidos(valor):
    assert validar_cedula_colombiana(valor) is False
