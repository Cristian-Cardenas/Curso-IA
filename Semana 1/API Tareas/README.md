# API de Tareas - Semana 1

API RESTful construida con FastAPI para gestión de tareas con fechas límite y filtrado de vencidas.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/tareas` | Listar todas las tareas. Query params: `hecha=true/false`, `vencidas=true/false` |
| `GET` | `/tareas/vencidas` | Listar solo tareas vencidas (fecha límite pasada y no hechas) |
| `GET` | `/tareas/{id}` | Obtener una tarea por ID (404 si no existe) |
| `POST` | `/tareas` | Crear nueva tarea (201) |
| `PATCH` | `/tareas/{id}` | Actualizar campos `hecha` y/o `fecha_limite` (404 si no existe) |
| `DELETE` | `/tareas/{id}` | Eliminar tarea (204, 404 si no existe) |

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

- `fecha_limite`: opcional, formato ISO `YYYY-MM-DD`
- `fecha_creacion`: se asigna automáticamente al crear
- Tarea **vencida**: `fecha_limite` pasada y `hecha == false`

## Ejemplos

### Crear tarea con fecha límite
```bash
curl -X POST http://localhost:8000/tareas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Entregar informe", "fecha_limite": "2026-12-20"}'
```

### Listar tareas vencidas
```bash
curl http://localhost:8000/tareas/vencidas
```

### Filtrar por estado y vencidas
```bash
# Solo pendientes
curl "http://localhost:8000/tareas?hecha=false"

# Solo vencidas
curl "http://localhost:8000/tareas?vencidas=true"

# Pendientes y no vencidas
curl "http://localhost:8000/tareas?hecha=false&vencidas=false"
```

### Marcar como hecha
```bash
curl -X PATCH http://localhost:8000/tareas/1 \
  -H "Content-Type: application/json" \
  -d '{"hecha": true}'
```

## Ejecutar localmente

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Documentación interactiva: http://localhost:8000/docs

## Tests

```bash
python -m pytest test_main.py -v
```

13 tests cubriendo:
- CRUD básico
- Filtrado por estado (`hecha`)
- Fechas límite (crear, actualizar)
- Endpoint `/tareas/vencidas`
- Query param `vencidas=true/false`
- Casos 404 (no encontrado)