# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `datos/liga.py` (función `posiciones` y salida en `__main__`), más la consulta `datos/sql/posiciones.sql`.

Por qué son dos archivos: `datos/README.md` pide explícitamente "una consulta nueva `sql/posiciones.sql` y su función en `liga.py`". Además, `docs/estandares/datos.md` prohíbe el SQL como string dentro de Python y exige una función por consulta que solo llama a `consultar`. La consulta y su función son una sola pieza de código: la regla general de un archivo no se puede cumplir sin violar el estándar del módulo, y ante un conflicto gana el del módulo (`general.md`).

## Enfoque
- Una CTE desdobla cada partido jugado en dos filas (local y visitante) con `UNION ALL`.
- Otra CTE lista todos los equipos del CSV. `LEFT JOIN` para que los que no jugaron aparezcan en 0.
- Se agrega por equipo, se calcula `dg` y `pts`, y se ordena por pts, dg, gf, equipo.
- `posiciones(base)` solo llama a `consultar`. `__main__` imprime la tabla numerada.

## Estándares que aplican
- SQL: sin `SELECT *`, alias con `AS`, filtro `IS NOT NULL` en ambos goles, sin `COALESCE` sobre goles, puntos con nombre, máximo 25 líneas.
- Python: type hints, docstring con las columnas, función máximo 20 líneas.
- Tests: `test_ca<N>_...`, `test_hu1_...`, CSV chico en `tmp_path` para casos borde.

## Riesgos y casos borde
- El límite de 25 líneas de SQL es justo.
- Un equipo sin partidos jugados: `SUM` da `NULL`, hay que convertirlo a 0 (sobre los agregados, no sobre los goles).

## Corrección post-revisión
El Enfoque de arriba es el plan original aprobado y se conserva como historia. Esto describe lo que se implementó, según la revisión (`revision.md`).

- **SQL:** la CTE `lados` desdobla **todos** los partidos (local y visitante) con `UNION ALL` y agrega la marca `jugado` = `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`. No hay CTE de equipos ni `LEFT JOIN`: como todo equipo del CSV tiene al menos una fila en `lados`, aparece aunque no haya jugado.
- **La marca `jugado` en cada estadística:** `pj` = `SUM(jugado)`; `pg`, `pe` y `pp` = `SUM(jugado AND <comparación>)`, que da 0 cuando `jugado` es 0; `gf` y `gc` = `SUM(CASE WHEN jugado THEN gol ELSE 0 END)`; `dg` y `pts` se calculan a partir de los anteriores. Los agregados nunca dan `NULL`, así que no hace falta `COALESCE`.
- **Salida:** el bloque `if __name__ == "__main__":` de `liga.py` imprime los goles por fecha y después la tabla numerada con `enumerate`. No hay función auxiliar de impresión.
