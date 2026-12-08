# Tareas: Tabla de posiciones

**Módulo:** datos
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): CA-1 a CA-4 en `tests/test_posiciones.py`. Correr: tienen que fallar por falta de funcionalidad.
- [x] T2 **Verde** (codeador): `sql/posiciones.sql` y `posiciones()` en `liga.py`. Correr: pasan los unitarios. Decir cómo probarlo a mano (menos de 5 líneas).
- [x] T3 **Prueba humana** (persona): prueba a mano y da el OK. **PARAR hasta el OK.** Solo la persona marca esta tarea.
- [x] T4 **E2E** (testeador): `test_hu1_...` en `tests/test_e2e.py`. Verifica la tabla numerada (primera y última línea) y que sigue la salida de goles por fecha. Correr: pasan todos los E2E.
- [x] T5 **Cierre y documentación** (codeador): agregar al `README.md` del módulo qué hace lo nuevo y cómo probarlo. Pasar `spec.md` a `implementada`. Resumen final (menos de 8 líneas).

## Correcciones post-revisión
Aprobadas por la persona después de la primera revisión (`revision.md`). No cambian el comportamiento ni la salida de la CLI.

- [x] R1 `plan.md`: documentar el SQL implementado (marca `jugado`) y la salida real.
- [x] R2 `liga.py`: la tabla numerada se imprime directamente en `__main__`; se quitó `imprimir_posiciones` (ya no hacía falta). La salida es idéntica.
- [x] R3 Tests nuevos: type hints (`tmp_path: Path`, `-> None`, `escribir_csv(...) -> Path`) sin cambiar asserts, datos ni valores esperados.
