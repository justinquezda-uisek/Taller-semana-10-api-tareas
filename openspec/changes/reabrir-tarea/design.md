## Contexto
API de la semana 9 en Python y FastAPI. Un solo archivo `main.py`; las tareas viven en la lista en memoria `tasks`.

## Decisión técnica
- Nueva función `reopen_task` en `main.py`, ruta `PUT /tasks/{task_id}/reopen`, siguiendo el patrón de `complete_task`.
- Se recorre `tasks` buscando el id.
  - Si no existe: `HTTPException` 404 «Tarea no encontrada».
  - Si `completed` es `False`: se devuelve la tarea más el campo `message` = «La tarea ya está pendiente», sin modificar nada.
  - Si `completed` es `True`: se cambia a `False` y se devuelve la tarea.

## Verificación
- Escenario 1: completar una tarea, `PUT .../reopen` → 200 y `completed: false`; confirmar con `GET /tasks`.
- Escenario 2: repetir `PUT .../reopen` → 200, `completed: false` y el mensaje.
- Adicional: id inexistente → 404.

## Arquitectura y atributos de calidad
- Se conserva Python, FastAPI y la lista `tasks` en memoria; un solo proceso con Uvicorn.
- El cambio se aplica únicamente en `reopen_task` (`main.py`).
- **Mantenibilidad:** la regla de reapertura está en una sola función; se verifica comprobando que ningún otro punto de `main.py` duplica la lógica.
- **Confiabilidad:** reabrir un id inexistente devuelve 404 y `GET /tasks` muestra la lista sin cambios.

## Principios de diseño
- **SRP y cohesión:** la regla de reapertura se aplica en `reopen_task`, que solo se encarga de reabrir; la ruta está junto a `complete_task`, que maneja el mismo estado.
- **Bajo acoplamiento:** la regla se prueba directamente contra la API (Swagger/HTTP) sin depender de ninguna pantalla propia; Swagger es solo un cliente.
- **DRY:** la regla está escrita una sola vez, en `reopen_task`. Si otra operación la necesitara, se extraería a una función compartida.
- **KISS:** el cambio mínimo es una ruta nueva que cambia `completed` a `False`, sin modelos, bases de datos ni campos nuevos.

## Aprobación del diseño
- Revisó: Justin Smith Quezada Ponce
- Decisión: Aprobado
- Motivo: conserva Python, FastAPI y las operaciones de la semana 9, y explica cómo verificar los dos escenarios.