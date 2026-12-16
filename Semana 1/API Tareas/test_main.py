from datetime import date, timedelta
from fastapi.testclient import TestClient
from main import app
cliente = TestClient(app)

def _manana():
    return (date.today() + timedelta(days=1)).isoformat()

def _ayer():
    return (date.today() - timedelta(days=1)).isoformat()

def test_crear_y_listar():
    respuesta = cliente.post("/tareas", json={"titulo": "Estudiar FastAPI"})
    assert respuesta.status_code == 201
    tarea = respuesta.json()
    assert tarea["titulo"] == "Estudiar FastAPI"
    assert tarea["hecha"] is False
    assert "fecha_limite" in tarea
    assert "fecha_creacion" in tarea
    lista = cliente.get("/tareas").json()
    assert tarea in lista

def test_crear_con_fecha_limite():
    respuesta = cliente.post("/tareas", json={"titulo": "Con deadline", "fecha_limite": _manana()})
    assert respuesta.status_code == 201
    tarea = respuesta.json()
    assert tarea["fecha_limite"] == _manana()

def test_obtener_tarea_existente():
    creada = cliente.post("/tareas", json={"titulo": "Leer documentación"}).json()
    respuesta = cliente.get(f"/tareas/{creada['id']}")
    assert respuesta.status_code == 200
    assert respuesta.json() == creada

def test_obtener_tarea_inexistente():
    respuesta = cliente.get("/tareas/999999")
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_actualizar_tarea_marcar_hecha():
    creada = cliente.post("/tareas", json={"titulo": "Tarea para actualizar"}).json()
    assert creada["hecha"] is False
    respuesta = cliente.patch(f"/tareas/{creada['id']}", json={"hecha": True})
    assert respuesta.status_code == 200
    actualizada = respuesta.json()
    assert actualizada["hecha"] is True
    assert actualizada["id"] == creada["id"]
    assert actualizada["titulo"] == creada["titulo"]
    get_resp = cliente.get(f"/tareas/{creada['id']}")
    assert get_resp.json()["hecha"] is True

def test_actualizar_fecha_limite():
    creada = cliente.post("/tareas", json={"titulo": "Sin deadline"}).json()
    respuesta = cliente.patch(f"/tareas/{creada['id']}", json={"fecha_limite": _manana()})
    assert respuesta.status_code == 200
    assert respuesta.json()["fecha_limite"] == _manana()

def test_actualizar_tarea_inexistente():
    respuesta = cliente.patch("/tareas/999999", json={"hecha": True})
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_eliminar_tarea():
    creada = cliente.post("/tareas", json={"titulo": "Tarea para eliminar"}).json()
    respuesta = cliente.delete(f"/tareas/{creada['id']}")
    assert respuesta.status_code == 204
    get_resp = cliente.get(f"/tareas/{creada['id']}")
    assert get_resp.status_code == 404
    lista = cliente.get("/tareas").json()
    assert creada not in lista

def test_eliminar_tarea_inexistente():
    respuesta = cliente.delete("/tareas/999999")
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_filtrar_tareas_por_estado_hechas():
    t1 = cliente.post("/tareas", json={"titulo": "Pendiente"}).json()
    t2 = cliente.post("/tareas", json={"titulo": "Hecha"}).json()
    cliente.patch(f"/tareas/{t2['id']}", json={"hecha": True})
    hechas = cliente.get("/tareas?hecha=true").json()
    pendientes = cliente.get("/tareas?hecha=false").json()
    assert all(t["hecha"] is True for t in hechas)
    assert all(t["hecha"] is False for t in pendientes)
    assert any(t["id"] == t2["id"] for t in hechas)
    assert any(t["id"] == t1["id"] for t in pendientes)
    assert not any(t["id"] == t1["id"] for t in hechas)
    assert not any(t["id"] == t2["id"] for t in pendientes)

def test_filtrar_tareas_sin_filtro():
    cliente.post("/tareas", json={"titulo": "A"}).json()
    cliente.post("/tareas", json={"titulo": "B"}).json()
    todas = cliente.get("/tareas").json()
    assert len(todas) >= 2

def test_listar_vencidas_endpoint():
    t1 = cliente.post("/tareas", json={"titulo": "Vencida", "fecha_limite": _ayer()}).json()
    t2 = cliente.post("/tareas", json={"titulo": "Futura", "fecha_limite": _manana()}).json()
    t3 = cliente.post("/tareas", json={"titulo": "Sin fecha"}).json()
    t4 = cliente.post("/tareas", json={"titulo": "Vencida pero hecha", "fecha_limite": _ayer()}).json()
    cliente.patch(f"/tareas/{t4['id']}", json={"hecha": True})
    vencidas = cliente.get("/tareas/vencidas").json()
    assert len(vencidas) == 1
    assert vencidas[0]["id"] == t1["id"]

def test_filtrar_vencidas_query_param():
    t1 = cliente.post("/tareas", json={"titulo": "Vencida query", "fecha_limite": _ayer()}).json()
    t2 = cliente.post("/tareas", json={"titulo": "Futura query", "fecha_limite": _manana()}).json()
    vencidas = cliente.get("/tareas?vencidas=true").json()
    ids_vencidas = {t["id"] for t in vencidas}
    assert t1["id"] in ids_vencidas
    assert t2["id"] not in ids_vencidas
    no_vencidas = cliente.get("/tareas?vencidas=false").json()
    ids_no_vencidas = {t["id"] for t in no_vencidas}
    assert t1["id"] not in ids_no_vencidas
    assert t2["id"] in ids_no_vencidas