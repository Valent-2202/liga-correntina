# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué | Formato | Ejemplo |
|---|---|---|
| Módulos Python | `snake_case.py` | `liga.py` |
| Funciones y variables | `snake_case` | `goles_por_fecha` |
| Constantes | `UPPER_SNAKE_CASE` | `RAIZ` |
| Consultas SQL | `sql/<nombre_consulta>.sql` | `goles_por_fecha.sql` |
| CSV | `data/<plural>.csv` | `partidos.csv` |
| Tablas y columnas SQL | `snake_case`, plural la tabla | `partidos`, `goles_local` |
| Tests | `tests/test_<tema>.py` | `test_liga.py` |
| Funciones de test | `test_ca<N>_<frase>` | `test_ca1_suma_goles_por_fecha` |
| E2E | `tests/test_e2e.py`, `@pytest.mark.e2e` | |
| Funciones E2E | `test_hu<N>_<frase>` | `test_hu1_muestra_la_tabla` |

## Arquitectura

```
liga.py       cargar (CSV -> SQLite) y consultar (ejecuta sql/<nombre>.sql)
sql/          una consulta por archivo
data/         CSV de ejemplo
tests/        pytest
```

- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS`. Parámetros con `?`, nunca concatenar strings.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente.
  - Las estadísticas de partidos jugados filtran con
    `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`.
  - Prohibido `COALESCE(goles, 0)`: convierte un partido sin jugar en un 0-0.
  - Ese filtro no decide si un equipo sin partidos jugados aparece o no en el
    resultado: eso lo define la spec.
- Si el orden del resultado es parte del contrato, `ORDER BY` completo y
  determinista. Los criterios de desempate de negocio los define la spec.
- Se permiten CTE (`WITH`) y `UNION ALL` cuando mejoran la lectura.
- Valores de negocio con significado (por ejemplo, puntos) con nombre: columna
  con alias o CTE. La CTE no es obligatoria para cada literal.
- Consulta: máximo 25 líneas, CTE incluidas.

## Python

- Type hints en funciones nuevas.
- Firma de una función de consulta: `def <nombre>(base: sqlite3.Connection) -> list[tuple]`.
- Docstring de una línea en funciones públicas. En las de consulta, nombra las
  columnas del resultado en orden: es parte del contrato.
- `pathlib.Path`, no concatenar rutas con strings.
- `consultar` hoy no recibe parámetros. Se le agrega un `parametros` opcional
  solo si una feature aprobada lo necesita.
- El `print` dentro de `if __name__ == "__main__":` es la salida del script y
  está permitido. Lo prohibido es el `print` de debug.

## Tests

- pytest. Comandos, desde `datos/` (`pytest.ini` define `pythonpath = .`):
  `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.
- Para casos borde, un test puede armar un CSV chico en `tmp_path` y pasarlo a
  `cargar(ruta)`. El E2E usa el CSV real.
- Los tests existentes que no siguen `test_ca<N>_` no se renombran. El formato
  rige para los tests nuevos.
