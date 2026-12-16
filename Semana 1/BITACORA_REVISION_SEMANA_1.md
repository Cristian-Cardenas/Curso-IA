# H.1 Bitácora de revisión de código (Semana 1)

| N.° | Qué le pedí al agente | Qué generó | Qué acepté, corregí o rechacé | Por qué |
|-----|----------------------|------------|-------------------------------|---------|
| 1 | Verificar estado actual de la API y agregar 3 endpoints faltantes: marcar tarea como hecha, eliminar tarea, filtrar por estado | Análisis del código existente: GET `/tareas/{id}` ya existía (404 si no existe). Faltaban: PATCH `/tareas/{id}`, DELETE `/tareas/{id}`, y query param `hecha` en GET `/tareas` | Acepté el análisis | El endpoint GET por ID ya cumplía el requisito de devolver 404 |
| 2 | Implementar endpoint PATCH `/tareas/{id}` para marcar tarea como hecha | Agregué modelo `TareaActualizar` con campo opcional `hecha: bool` y endpoint PATCH que actualiza solo el campo enviado | Acepté la implementación | Uso de PATCH para actualización parcial, modelo separado para validación, mantiene 404 si no existe |
| 3 | Implementar endpoint DELETE `/tareas/{id}` para eliminar tarea | Agregué endpoint DELETE con status 204 (No Content) y 404 si no existe | Acepté la implementación | Status 204 es estándar para DELETE exitoso sin body de respuesta |
| 4 | Implementar filtrado por estado en GET `/tareas` | Agregué query parameter opcional `hecha: bool` con `Query(None)` que filtra la lista in-memory | Acepté la implementación | Permite `?hecha=true` (hechas), `?hecha=false` (pendientes), sin param = todas |
| 5 | Mejorar formateo y tipado del código | Agregué imports `Query`, `Optional`, tipado explícito en modelos y funciones | Acepté los cambios | Código más legible, tipado estricto, documentación automática en OpenAPI |

## Endpoints finales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/tareas` | Listar todas (con `?hecha=true/false` para filtrar) |
| GET | `/tareas/{id}` | Obtener una (404 si no existe) |
| POST | `/tareas` | Crear nueva (201) |
| PATCH | `/tareas/{id}` | Actualizar campo `hecha` (404 si no existe) |
| DELETE | `/tareas/{id}` | Eliminar (204, 404 si no existe) |