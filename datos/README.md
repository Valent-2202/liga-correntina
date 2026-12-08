# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones (implementada)

`posiciones(base)` en `liga.py` ejecuta `sql/posiciones.sql` y devuelve
`(equipo, pj, pg, pe, pp, gf, gc, dg, pts)`: victoria 3, empate 1, ordenada por
pts, dg, gf y equipo. Los partidos sin jugar no suman. `python liga.py` la muestra
numerada debajo de los goles por fecha. Spec: `specs/tabla-posiciones/`.
