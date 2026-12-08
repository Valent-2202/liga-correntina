# Revisión: Tabla de posiciones

**Módulo:** datos
**Revisor:** agente `revisor` (contexto limpio), contra `spec.md`, `plan.md`, `tasks.md`, `docs/estandares/general.md` y `docs/estandares/datos.md`.
**Resultado:** cumple la spec. 2 desvíos menores contra plan/tasks y 2 dudas de estándar.

## Historias de usuario
- **HU-1:** cumplida. La prueba `test_hu1_muestra_la_tabla_de_posiciones_numerada` (`tests/test_e2e.py:18`) verifica `Fecha 1: 10 goles` y las líneas 1 y 8 de la tabla.

## Criterios de aceptación (`tests/test_posiciones.py`)
- **CA-1:** cumplido por `test_ca1_...` (l.12).
- **CA-2:** cumplido por `test_ca2_...` (l.19).
- **CA-3:** cumplido por `test_ca3_...` (l.31). Con el CSV real cubre también los desempates por dg (river/curupay) y por gf (camba-cua/mandiyu).
- **CA-4:** cumplido por `test_ca4_...` (l.42).

## Flujo
- **Rojo (T1):** `ImportError` al recolectar los tests, porque `posiciones` no existía. Es un rojo válido por falta de funcionalidad.
- **T3 antes del E2E:** sí. La persona marcó T3 después de la prueba manual y recién después se escribió el E2E. Los archivos solos no permiten verificar ese orden.
- **Tareas:** T1 a T5 están marcadas.

## Desvíos contra plan y tareas
1. `plan.md` (Enfoque) dice que se desdobla "cada partido jugado" y que hay una CTE de equipos con `LEFT JOIN`. El SQL final desdobla todos los partidos con una columna `jugado` y no usa `LEFT JOIN`. El resultado es equivalente, pero el plan quedó desactualizado.
2. `imprimir_posiciones` (`liga.py:45`) no figura en el plan ni en las tareas. El plan dice que imprime `__main__`.

## Casos borde sin test
- Un partido con un solo gol vacío (por ejemplo `1,a,b,2,`). Lo cubre el supuesto de CSV válido de la spec; es menor.

## Código solo para pasar tests
- Ninguno.

## Fuera de alcance
- Nada. Los dos archivos de código (`sql/posiciones.sql` y `liga.py`) están justificados en `plan.md`.

## Estándares
- `liga.py:48`: hay un `print` dentro de `imprimir_posiciones`, fuera del bloque `if __name__ == "__main__":`. `datos.md` solo permite explícitamente el de `__main__`. No es un print de debug (solo se llama desde `__main__`), pero hay que confirmar si es aceptable.
- `tests/test_posiciones.py`: `escribir_csv` y las funciones de test no tienen type hints. `datos.md` pide "Type hints en funciones nuevas"; es menor, si la regla aplica también a tests.
- El SQL cumple: 24 de 25 líneas, sin `COALESCE` sobre goles, `ORDER BY` determinista y puntos con nombre en la CTE `puntos`.
- Nombres, límites y docstring de `posiciones`: cumplen.

## Feedback para la clase
- `docs/spec-plantilla.md` dice que cada criterio de aceptación "lo prueba un test e2e". La skill `sdd-mini` dice "un test por criterio, un E2E por historia". En esta tarea se siguió la skill: 4 tests unitarios para los criterios y 1 E2E para la historia.

---

# Correcciones post-revisión

Aprobadas por la persona después de la primera revisión. No cambian el comportamiento ni la salida de la CLI.

| Hallazgo | Corrección |
|---|---|
| 1. Plan con el SQL viejo | `plan.md`: nueva sección "Corrección post-revisión" con el SQL real (marca `jugado`, sin `LEFT JOIN`). El Enfoque original se conserva como historia. |
| 2. `imprimir_posiciones` sin documentar | Se quitó la función. `plan.md` y `tasks.md` (R1 a R3) documentan la salida real. |
| 3. `print` fuera de `__main__` | `liga.py`: la tabla numerada se imprime directamente en `if __name__ == "__main__":`. |
| 4. Tests nuevos sin type hints | `tmp_path: Path`, `*filas: str`, `-> Path` y `-> None`, en `test_posiciones.py` y en `test_hu1_...`. Sin cambios en asserts, datos ni valores esperados. |

Verificación:
- Unitarios: 5 passed.
- E2E: 2 passed.
- Suite completa: 7 passed.
- `python liga.py`: salida idéntica a la aprobada en T3.

# Segunda revisión

**Revisor:** agente `revisor` (contexto limpio), contra la spec, `general.md` y `datos.md`.
**Resultado:** cumple la spec. Los 4 hallazgos de la primera revisión están resueltos. Hay 1 duda menor nueva. El revisor no corrió los tests ni la CLI y no pudo ver el diff de git.

- **HU-1:** cumplida por `test_hu1_muestra_la_tabla_de_posiciones_numerada` (`tests/test_e2e.py:18`).
- **CA-1 a CA-4:** cumplidos (`tests/test_posiciones.py`, l.14, 21, 33 y 44).
- **Tareas:** T1 a T5 y R1 a R3 están marcadas y coinciden con el código.
- **Código solo para pasar tests:** ninguno. **Fuera de alcance:** nada; no hay funcionalidad nueva.
- **Caso borde sin test:** sigue sin test un partido con un solo gol vacío. Lo cubre el supuesto de CSV válido, y la marca `jugado` también lo excluye.

## Hallazgos de la primera revisión
1. Resuelto. Detalle: el riesgo "SUM da NULL, hay que convertirlo a 0" de `plan.md` quedó viejo, pero la corrección aclara que no hace falta `COALESCE`.
2. Resuelto.
3. Resuelto. Solo quedan `print` dentro de `__main__`.
4. Resuelto. El E2E que ya existía no tiene type hints, pero no corresponde tocarlo.

## Marca `jugado` y regla de NULL
- `jugado` vale siempre 0 o 1, nunca `NULL`, porque `IS NOT NULL` no devuelve `NULL`.
- `pj` = `SUM(jugado)`.
- `pg`, `pe` y `pp` usan `SUM(jugado AND ...)`. En SQLite `0 AND NULL` da 0 (verificado).
- `gf` y `gc` usan `CASE WHEN jugado ... ELSE 0`.
- `dg` y `pts` se calculan a partir de los anteriores.

Un partido sin jugar no suma a ninguna estadística. Se cumple la regla de `datos.md`: usa el filtro exacto sobre los dos goles, no hay `COALESCE` y el filtro no decide qué equipos aparecen.

## Estándares
- SQL: cumple (24 de 25 líneas, sin `SELECT *`, alias con `AS`, puntos con nombre, `ORDER BY` determinista).
- Python: cumple.
- **Duda menor:** `general.md` pide prefijo `es`/`tiene`/`hay` en los booleanos, y el alias SQL `jugado` no lo tiene (podría ser `es_jugado`). Falta confirmar si la regla aplica también a los alias de SQL. Queda abierta para que decida la persona.
