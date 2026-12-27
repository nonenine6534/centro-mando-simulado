# Centro de mando simulado

Panel de consola que resume unidades, alertas y tareas de un ejercicio simulado. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), datos ficticios.

## Problema que resuelve
En un ejercicio, una lista plana de tareas y alertas esconde lo urgente. Este panel ordena **alertas y tareas pendientes por prioridad**, cuenta unidades operativas y permite completar tareas sin borrar el historial.

## Cómo ejecutarlo
```bash
python3 main.py
python3 test_main.py
```
Sin dependencias externas.

## Ejemplo
```text
Unidades operativas: 2/3
ALERTA [alta] Viento fuerte en la zona de ejercicio
Tareas pendientes por prioridad:
- [alta] Suspender práctica al aire libre (Bravo)
```

## Mejora del 2026-12-27
- Modelo propio (unidades, alertas y tareas con prioridad) en vez de un gestor genérico repetido.
- Pendientes ordenadas por prioridad, completar tarea y validación de prioridades.
- `test_main.py` con 2 pruebas.
