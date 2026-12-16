"""Validación estructural de una cédula de ciudadanía colombiana (NUIP).

Aclaración importante:
    La cédula de ciudadanía NO posee un dígito de verificación oficial
    (a diferencia del NIT). Por lo tanto este módulo valida **estructura y
    formato**, no autenticidad. Comprobar que una cédula existe de verdad
    requiere consultar la fuente oficial (Registraduría), no un algoritmo.
"""

from __future__ import annotations

# Rango de longitud asumido por convención:
# las cédulas antiguas tienen ~6-8 dígitos y las modernas hasta 10.
MIN_DIGITOS = 6
MAX_DIGITOS = 10


def validar_cedula_colombiana(valor: str | int) -> bool:
    """Devuelve ``True`` si ``valor`` tiene formato de cédula colombiana.

    Reglas aplicadas:
      1. Acepta ``int`` o ``str``; ignora espacios exteriores y puntos de miles.
      2. Debe contener únicamente dígitos ASCII (0-9).
      3. Longitud entre ``MIN_DIGITOS`` y ``MAX_DIGITOS``.
      4. No puede empezar con cero.
      5. No puede estar formada por un solo dígito repetido (filtro anti-relleno).

    Los ``bool`` se rechazan explícitamente porque en Python ``bool`` es
    subclase de ``int`` (``True == 1``).
    """
    # bool es subclase de int: hay que descartarlo ANTES de tratarlo como número.
    if isinstance(valor, bool):
        return False

    if isinstance(valor, int):
        texto = str(valor)
    elif isinstance(valor, str):
        texto = valor.strip()
        # Rechazar si empieza o termina con punto: un punto final/suelto
        # no es un separador de miles válido.
        if texto.startswith(".") or texto.endswith("."):
            return False
        texto = texto.replace(".", "")
    else:
        return False

    # isdigit() acepta dígitos Unicode (p. ej. "١٢٣"); exigimos ASCII real.
    if not (texto.isascii() and texto.isdigit()):
        return False
    if not (MIN_DIGITOS <= len(texto) <= MAX_DIGITOS):
        return False
    if texto[0] == "0":
        return False
    if len(set(texto)) == 1:
        return False

    return True
