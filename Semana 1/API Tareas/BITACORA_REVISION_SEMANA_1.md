# H.1 Bitácora de revisión de código (Semana 1)

| N.° | Qué le pedí al agente | Qué generó | Qué acepté, corregí o rechacé | Por qué |
|-----|----------------------|------------|-------------------------------|---------|
| 1 | Verificar estado actual de la API y agregar 3 endpoints faltantes: marcar tarea como hecha, eliminar tarea, filtrar por estado | Análisis del código existente: GET `/tareas/{id}` ya existía (404 si no existe). Faltaban: PATCH `/tareas/{id}`, DELETE `/tareas/{id}`, y query param `hecha` en GET `/tareas` | Acepté el análisis | El endpoint GET por ID ya cumplía el requisito de devolver 404 |
| 2 | Implementar endpoint PATCH `/tareas/{id}` para marcar tarea como hecha | Agregué modelo `TareaActualizar` con campo opcional `hecha: bool` y endpoint PATCH que actualiza solo el campo enviado | Acepté la implementación | Uso de PATCH para actualización parcial, modelo separado para validación, mantiene 404 si no existe |
| 3 | Implementar endpoint DELETE `/tareas/{id}` para eliminar tarea | Agregué endpoint DELETE con status 204 (No Content) y 404 si no existe | Acepté la implementación | Status 204 es estándar para DELETE exitoso sin body de respuesta |
| 4 | Implementar filtrado por estado en GET `/tareas` | Agregué query parameter opcional `hecha: bool` con `Query(None)` que filtra la lista in-memory | Acepté la implementación | Permite `?hecha=true` (hechas), `?hecha=false` (pendientes), sin param = todas |
| 5 | Mejorar formateo y tipado del código | Agregué imports `Query`, `Optional`, tipado explícito en modelos y funciones | Acepté los cambios | Código más legible, tipado estricto, documentación automática en OpenAPI |
| 6 | Agregar tests automáticos para endpoints nuevos (PATCH, DELETE, filtro) | 6 nuevos tests en `test_main.py`: actualizar hecha, actualizar inexistente, eliminar, eliminar inexistente, filtrar hechas/pendientes, sin filtro | Acepté la implementación | Cobertura completa de casos felices y边界 (404) para cada endpoint nuevo |
| 7 | **Agregar campo `fecha_limite` y endpoint de tareas vencidas** | Modelo `TareaNueva` extendido con `fecha_limite: Optional[date]`, nuevo endpoint `GET /tareas/vencidas`, query param `vencidas=true/false` en `/tareas`, helper `_es_vencida()` | **Corrección**: Inicialmente `vencidas=false` no filtraba, lo corregí para que excluya vencidas | El query param booleano opcional requiere manejar 3 estados: `None` (sin filtro), `True` (solo vencidas), `False` (sin vencidas). Primera versión solo manejaba `True` |
| 8 | **Decidir formato de fecha** | Usé `date` de Python (ISO `YYYY-MM-DD`) en lugar de `datetime` o string libre | **Decisión aceptada** | `date` es nativo de Pydantic/FastAPI, valida automáticamente, serializa a ISO 8601, y es suficiente para "fecha límite" sin hora |
| 9 | **Definir qué es "tarea vencida"** | Regla: `fecha_limite < hoy` AND `hecha == False` | **Decisión aceptada** | Una tarea hecha ya no está "vencida" aunque la fecha pasó; tareas sin fecha límite nunca vencen |
| 10 | Tests para nuevas funcionalidades de fechas y vencidas | 4 tests nuevos: `test_crear_con_fecha_limite`, `test_actualizar_fecha_limite`, `test_listar_vencidas_endpoint`, `test_filtrar_vencidas_query_param` | Acepté la implementación | Cobertura de creación, actualización, endpoint dedicado y query param con casos borde (hecha, sin fecha, futura) |

## Endpoints finales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/tareas` | Listar todas (query: `hecha=true/false`, `vencidas=true/false`) |
| GET | `/tareas/vencidas` | Listar solo tareas vencidas (fecha límite pasada y no hechas) |
| GET | `/tareas/{id}` | Obtener una (404 si no existe) |
| POST | `/tareas` | Crear nueva (201), acepta `fecha_limite` opcional |
| PATCH | `/tareas/{id}` | Actualizar `hecha` y/o `fecha_limite` (404 si no existe) |
| DELETE | `/tareas/{id}` | Eliminar (204, 404 si no existe) |

## Modelo de datos

```json
{
  "id": 1,
  "titulo": "Estudiar FastAPI",
  "hecha": false,
  "fecha_limite": "2026-12-20",
  "fecha_creacion": "2026-12-16"
}
```

## Evidencia de tests (13 tests pasando)

```
============================= test session starts =============================
collected 13 items

test_main.py::test_crear_y_listar PASSED
test_main.py::test_crear_con_fecha_limite PASSED
test_main.py::test_obtener_tarea_existente PASSED
test_main.py::test_obtener_tarea_inexistente PASSED
test_main.py::test_actualizar_tarea_marcar_hecha PASSED
test_main.py::test_actualizar_fecha_limite PASSED
test_main.py::test_actualizar_tarea_inexistente PASSED
test_main.py::test_eliminar_tarea PASSED
test_main.py::test_eliminar_tarea_inexistente PASSED
test_main.py::test_filtrar_tareas_por_estado_hechas PASSED
test_main.py::test_filtrar_tareas_sin_filtro PASSED
test_main.py::test_listar_vencidas_endpoint PASSED
test_main.py::test_filtrar_vencidas_query_param PASSED

========================= 13 passed, 1 warning in 0.41s =======================
```

## Resumen de correcciones/decisiones justificadas (mínimo 3)

1. **Corrección #7**: Query param `vencidas=false` no filtraba inicialmente → corregido para excluir vencidas
2. **Decisión #8**: Formato de fecha `date` (ISO) vs `datetime`/string → `date` por validación nativa y simplicidad
3. **Decisión #9**: Definición de "vencida" = fecha pasada Y no hecha → excluye hechas y sin fecha límite
4. **Decisión implícita**: Endpoint dedicado `/tareas/vencidas` + query param `vencidas` en `/tareas` → flexibilidad para consumidores