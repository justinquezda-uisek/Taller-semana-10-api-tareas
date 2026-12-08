## ADDED Requirements

### Requirement: Reabrir una tarea completada
El sistema SHALL permitir reabrir una tarea completada mediante `PUT /tasks/{task_id}/reopen`, devolviendo HTTP 404 si el id no existe.

#### Scenario: Reabrir una tarea completada
- **WHEN** se reabre una tarea que está completada
- **THEN** la API devuelve HTTP 200 y la tarea con `completed: false`

#### Scenario: Reabrir una tarea ya pendiente
- **WHEN** se intenta reabrir una tarea que ya está pendiente
- **THEN** la API devuelve HTTP 200, conserva `completed: false` e incluye el mensaje «La tarea ya está pendiente»