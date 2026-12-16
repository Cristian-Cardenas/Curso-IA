from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="API de tareas")

class TareaNueva(BaseModel):
    titulo: str
    hecha: bool = False

class Tarea(TareaNueva):
    id: int

class TareaActualizar(BaseModel):
    hecha: Optional[bool] = None

tareas: dict[int, Tarea] = {}
siguiente_id = 1

@app.get("/tareas")
def listar(hecha: Optional[bool] = Query(None, description="Filtrar por estado: true=hechas, false=pendientes")) -> list[Tarea]:
    resultado = list(tareas.values())
    if hecha is not None:
        resultado = [t for t in resultado if t.hecha == hecha]
    return resultado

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
    return tarea

@app.delete("/tareas/{id_tarea}", status_code=204)
def eliminar(id_tarea: int):
    if id_tarea not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    del tareas[id_tarea]