from datetime import date, datetime
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="API de tareas")

class TareaNueva(BaseModel):
    titulo: str
    hecha: bool = False
    fecha_limite: Optional[date] = Field(None, description="Fecha límite en formato YYYY-MM-DD")

class Tarea(TareaNueva):
    id: int
    fecha_creacion: date = Field(default_factory=date.today)

class TareaActualizar(BaseModel):
    hecha: Optional[bool] = None
    fecha_limite: Optional[date] = None

tareas: dict[int, Tarea] = {}
siguiente_id = 1

def _es_vencida(tarea: Tarea) -> bool:
    if tarea.fecha_limite is None:
        return False
    return not tarea.hecha and tarea.fecha_limite < date.today()

@app.get("/tareas")
def listar(
    hecha: Optional[bool] = Query(None, description="Filtrar por estado: true=hechas, false=pendientes"),
    vencidas: Optional[bool] = Query(None, description="Filtrar tareas vencidas: true=solo vencidas, false=sin vencidas")
) -> list[Tarea]:
    resultado = list(tareas.values())
    if hecha is not None:
        resultado = [t for t in resultado if t.hecha == hecha]
    if vencidas is True:
        resultado = [t for t in resultado if _es_vencida(t)]
    elif vencidas is False:
        resultado = [t for t in resultado if not _es_vencida(t)]
    return resultado

@app.get("/tareas/vencidas")
def listar_vencidas() -> list[Tarea]:
    return [t for t in tareas.values() if _es_vencida(t)]

@app.get("/tareas/{id_tarea}")
def obtener(id_tarea: int) -> Tarea:
    tarea = tareas.get(id_tarea)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea

@app.post("/tareas", status_code=201)
def crear(datos: TareaNueva) -> Tarea:
    global siguiente_id
    tarea = Tarea(id=siguiente_id, **datos.model_dump())
    tareas[tarea.id] = tarea
    siguiente_id += 1
    return tarea

@app.patch("/tareas/{id_tarea}")
def actualizar(id_tarea: int, datos: TareaActualizar) -> Tarea:
    tarea = tareas.get(id_tarea)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    if datos.hecha is not None:
        tarea.hecha = datos.hecha
    if datos.fecha_limite is not None:
        tarea.fecha_limite = datos.fecha_limite
    return tarea

@app.delete("/tareas/{id_tarea}", status_code=204)
def eliminar(id_tarea: int):
    if id_tarea not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    del tareas[id_tarea]