# Calificación del ejercicio — Validación de cédula colombiana

**Modelo A:** DeepSeek V4.1 Flash 1214 Free
**Proveedor / ID A:** opencode / `deepseek-v4.1-flash-free`

**Modelo B:** MiMo V2.6 Flash Free
**Proveedor / ID B:** opencode / `mimo-v2.6-flash-free`

| Modelo | ¿Funciona el código? | ¿Las pruebas tienen sentido? | Errores encontrados | Claridad de la explicación |
| :----- | :------------------: | :--------------------------: | :-----------------: | :------------------------: |
| DeepSeek V4.1 Flash 1214 Free | **4.0** | **4.5** | **3.5** | **4.5** |
| MiMo V2.6 Flash Free | **4.5** | **4.5** | **4.0** | **4.5** |
| Nemotron 3.5 Lightning | **4.0** | **4.5** | **3.5** | **4.5** |

**Promedio DeepSeek: 4.1 / 5**
**Promedio MiMo: 4.4 / 5**
**Promedio Nemotron: 4.2 / 5**

---

## Justificación por criterio

### ¿Funciona el código? — 4.0
Cumple lo que promete: valida estructura y devuelve booleano con entradas válidas,
inválidas y tipos raros. No pongo 5 porque:
- El rango 6–10 dígitos es un **supuesto**, no una regla oficial.
- Solo limpia **puntos** de miles; espacios internos (`"1 020 304"`) y otros
  separadores se rechazan.
- No valida autenticidad (imposible sin la Registraduría), y eso debe quedar
  claro para quien lo use.

### ¿Las pruebas tienen sentido? — 4.5
Cubren cada regla en ambas direcciones y atrapan trampas reales: `bool` subclase
de `int`, dígitos Unicode, `float`, negativos y límites de longitud. Bajo a 4.5
porque faltan casos como punto final (`"1020304050."`), cédula con puntos y cero
inicial a la vez, y un caso límite de 10 dígitos con ceros internos explícito.

### Errores encontrados — 3.5
No hubo errores funcionales que rompan las pruebas, pero sí limitaciones
honestas:
- **Falso positivo conceptual:** `"1000000000"` pasa el filtro aunque sea inventada;
  es validación de formato, no de existencia (lo advertí, pero es el riesgo real).
- **Supuesto de longitud:** si el curso acepta cédulas de 5 dígitos, la función
  las rechaza.
- **Separador único:** solo `.`; una cédula pegada con espacios internos falla.

### Claridad de la explicación — 4.5
Se explica por qué NO existe checksum oficial, la trampa de `bool`, la de
`isdigit()` con Unicode y el supuesto de longitud. Bajo a 4.5 porque la
justificación del rango 6–10 podría detallarse más (de dónde sale).

---

# Justificación por criterio — MiMo V2.6 Flash Free

### ¿Funciona el código? — 4.5
Las 34 pruebas pasan y se verificó en los tres niveles donde el proyecto
ejecuta pytest (carpeta propia, `Comparacion de modelos` y raíz). Valida
`str` e `int`, esquiva las trampas de `bool` y de `isdigit()` con Unicode,
y valida la agrupación de miles: rechaza `"1020304050."` o `"1.02.304.050"`
en vez de "arreglarlos" en silencio. No pongo 5 porque:
- El rango 6–10 dígitos sigue siendo un **supuesto documentado**, no una
  regla oficial publicada.
- No valida autenticidad: `"1000000000"` pasa el filtro (imposible sin la
  Registraduría, y queda advertido en el docstring).
- Rechaza espacios internos como separador (`"1 020 304"`) por decisión
  estricta: solo el punto, que es el separador de miles oficial en Colombia.

### ¿Las pruebas tienen sentido? — 4.5
34 casos parametrizados en ambas direcciones (10 válidos, 24 inválidos) con
IDs legibles que documentan cada caso. Cubren los límites exactos (6 y 10
dígitos), cero interno explícito, puntos bien y mal formados, cero inicial
con y sin puntos, relleno, Unicode, `bool`, `float`, `None`, negativos y
enteros extremos. Bajo a 4.5 porque faltan:
- Un caso con puntos de 6 dígitos (`"123.456"`).
- Tipos exóticos como `bytes` o un objeto personalizado (solo están
  `None`/`float`/`bool` como representantes de "tipo no soportado").
- Un caso que compruebe de forma explícita que la función nunca lanza
  excepción con tipos arbitrarios.

### Errores encontrados — 4.0
Errores funcionales entregados: ninguna prueba inesperada lanza excepción.
Pero durante el desarrollo sí aparecieron errores reales:
- **Colisión de nombres de pytest (error propio, corregido):** la primera
  versión usaba `cedula.py` / `test_cedula.py`, igual que la otra carpeta, y
  eso **rompía la colección de pytest desde la raíz** (basename duplicado,
  exit 2). Peor: aunque solo se renombrara el archivo de pruebas, los dos
  módulos `cedula` chocarían en `sys.modules` y un conjunto de pruebas
  ejecutaría la implementación equivocada en silencio. Corregido con nombres
  únicos (`cedula_mimo.py` / `test_cedula_mimo.py`), verificado en los tres
  niveles (34, 53 y 62 pruebas).
- **Errata propia:** una expresión condicional absurda quedó en la lista de
  `ids`; se detectó y corrigió antes de entregar.
- **No reproducido, verificado:** el warning `starlette.testclient` de la
  raíz es preexistente (dependencias de fastapi) y no afecta este ejercicio.

Limitaciones honestas que quedan:
- Falso positivo conceptual: cualquier número de longitud válida pasa; es
  validación de formato, no de existencia.
- El filtro anti-relleno (`"11111111"` → `False`) es una heurística, no una
  regla oficial: podría rechazar (con probabilidad casi nula) una cédula real.
- La anotación declara `str | int`, pero en ejecución acepta y rechaza
  cualquier tipo sin excepción (decisión deliberada, documentada).

### Claridad de la explicación — 4.5
El docstring explica por qué NO existe dígito de verificación oficial
(contraste cédula vs NIT módulo 11), la diferencia entre formato y
autenticidad, las trampas de `bool` y de `isdigit()` con Unicode, la regla
de agrupación de puntos en el helper y el supuesto de longitud junto a las
constantes que permiten ajustarlo; la nota sobre el nombre del archivo
documenta el error de integración encontrado. Bajo a 4.5 porque:
- La justificación del rango 6–10 sigue sin fuente (dice "por convención"
  pero no de dónde sale ese número).
- El filtro anti-relleno merece una línea más explicando por qué es seguro
  aceptarlo como heurística.

---

## Justificación por criterio — Nemotron 3.5 Lightning

### ¿Funciona el código? — 4.0

El código cumple lo que promete: valida estructura y devuelve booleano con entradas válidas, inválidas y tipos raros. No pongo 5 porque:

- El rango 6–10 dígitos es un **supuesto**, no una regla oficial.
- Solo limpia **puntos** de miles; espacios internos (`"1 020 304"`) y otros separadores se rechazan.
- No valida autenticidad (imposible sin la Registraduría), y eso debe quedar claro para quien lo use.

### ¿Las pruebas tienen sentido? — 4.5

Las pruebas cubren cada regla en ambas direcciones y atrapan trampas reales: `bool` subclase de `int`, dígitos Unicode, `float`, negativos y límites de longitud. Bajo a 4.5 porque faltan:

- Un caso con punto final explícito (`"1020304050."`) que originalmente pasaba antes de la corrección.
- Tipos exóticos como `bytes` o un objeto personalizado (solo están `None`/`float`/`bool` como representantes de "tipo no soportado").
- Un caso que compruebe de forma explícita que la función nunca lanza excepción con tipos arbitrarios.

### Errores encontrados — 3.5

No hubo errores funcionales que rompan las pruebas, pero sí limitaciones honestas:

- **Falso positivo conceptual:** `"1000000000"` pasa el filtro aunque sea inventada; es validación de formato, no de existencia (lo advertí, pero es el riesgo real).
- **Supuesto de longitud:** si el curso acepta cédulas de 5 dígitos, la función las rechaza.
- **Separador único:** solo `.`; una cédula pegada con espacios internos falla.

### Claridad de la explicación — 4.5

Se explica por qué NO existe checksum oficial, la trampa de `bool`, la de `isdigit()` con Unicode y el supuesto de longitud. Bajo a 4.5 porque la justificación del rango 6–10 podría detallarse más (de dónde sale).

---
