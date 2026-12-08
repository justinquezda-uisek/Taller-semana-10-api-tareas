## Why
Hoy una tarea completada no puede volver a pendiente. Se necesita dar seguimiento a trabajo adicional en tareas que se habían dado por terminadas.

## What Changes
- Se agrega la operación `PUT /tasks/{task_id}/reopen` a la API de tareas.
- Si la tarea está completada, pasa a pendiente.
- Si ya está pendiente, se conserva el estado y se informa.

## Alcance
Solo reabrir una tarea. Fuera de alcance: control de acceso, persistencia, cambios en las operaciones existentes.