"""Validación de formato de la cédula de ciudadanía colombiana (NUIP).

Aclaración importante
---------------------
La cédula de ciudadanía colombiana NO tiene dígito de verificación oficial
(a diferencia del NIT, que usa el algoritmo módulo 11). Por eso este módulo
valida **estructura y formato**, nunca autenticidad: comprobar que un número
existe de verdad exige consultar la fuente oficial (Registraduría), no un
algoritmo local. Un número inventado como "1000000000" pasa esta validación.

Nota sobre el nombre del archivo
--------------------------------
Se llama ``cedula_mimo.py`` (y no ``cedula.py``) a propósito: dos carpetas
con archivos del mismo nombre rompen la colección de pytest al correr desde
la raíz del proyecto (basename duplicado) y, si el archivo de pruebas sí
fuera único, los dos módulos ``cedula`` chocarían en ``sys.modules`` y un
conjunto de pruebas ejecutaría la implementación equivocada en silencio.
"""

from __future__ import annotations

# Longitud por convención (supuesto, NO una regla oficial publicada):
# las cédulas más antiguas traen 6-8 dígitos y las modernas llegan a 10.
# Ajusta estas constantes si el ejercicio pide otro rango.
MIN_DIGITOS = 6
MAX_DIGITOS = 10

# En Colombia el separador de miles es el punto: "1.020.304.050".
SEPARADOR_MILES = "."


def _quitar_separadores(texto: str) -> str | None:
    """Elimina los puntos de miles solo si la agrupación es correcta.

    Regla: contando desde la derecha, todos los grupos deben tener
    3 dígitos y el primero entre 1 y 3. Devuelve ``None`` cuando la
    agrupación está mal formada (por ejemplo ``"1020304050."`` o
    ``"1.02.304.050"``), de modo que la entrada se rechaza en lugar de
    "arreglarla" en silencio.
    """
    if SEPARADOR_MILES not in texto:
        return texto
    partes = texto.split(SEPARADOR_MILES)
    cabecera, grupos = partes[0], partes[1:]
    if not (1 <= len(cabecera) <= 3) or not cabecera.isdigit():
        return None
    if any(len(grupo) != 3 or not grupo.isdigit() for grupo in grupos):
        return None
    return cabecera + "".join(grupos)


def validar_cedula_colombiana(valor: str | int) -> bool:
    """Devuelve ``True`` si ``valor`` tiene formato de cédula colombiana.

    Reglas aplicadas:

    1. Acepta ``str`` o ``int``; recorta espacios exteriores y elimina
       puntos de miles bien formados.
    2. Debe quedar únicamente con dígitos ASCII (0-9); ``"١٢٣"`` no vale.
    3. Longitud resultante entre ``MIN_DIGITOS`` y ``MAX_DIGITOS``.
    4. No puede empezar en cero (las cédulas no se empatan con ceros).
    5. No puede ser un mismo dígito repetido (filtro anti-relleno).

    Cualquier otro tipo (``None``, ``float``, ``bytes``, etc.) devuelve
    ``False`` en lugar de lanzar una excepción.

    Trampas de Python que este código ya evita:

    * ``bool`` es subclase de ``int``: sin comprobarlo antes, ``True``
      pasaría como el número ``1``.
    * ``"١٢٣".isdigit()`` devuelve ``True`` (acepta dígitos Unicode);
      por eso se exige adicionalmente ``isascii()``.
    """
    # bool ANTES que int: en Python bool es subclase de int (True == 1).
    if isinstance(valor, bool):
        return False

    if isinstance(valor, int):
        texto = str(valor)
    elif isinstance(valor, str):
        texto = valor.strip()
    else:
        return False

    normalizado = _quitar_separadores(texto)
    if normalizado is None:
        return False

    # isdigit() solo no basta: acepta dígitos Unicode; exigimos ASCII.
    if not (normalizado.isascii() and normalizado.isdigit()):
        return False
    if not (MIN_DIGITOS <= len(normalizado) <= MAX_DIGITOS):
        return False
    if normalizado[0] == "0":
        return False
    if len(set(normalizado)) == 1:
        return False

    return True
