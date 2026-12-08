# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
No hay forma de ver la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntos: victoria 3, empate 1, derrota 0.
- Columnas, en orden: `equipo, pj, pg, pe, pp, gf, gc, dg, pts`.
- Orden: `pts` desc, `dg` desc, `gf` desc, `equipo` asc.
- Partidos sin jugar (goles vacíos) no suman. Un equipo sin partidos jugados aparece con todo en 0. Los equipos salen de local y visitante de todo el CSV.
- Tabla de todo el torneo, sin parámetros. El equipo es el slug del CSV.
- La consulta no devuelve la posición. `python liga.py` numera de 1 a 8 sin posiciones compartidas, debajo de la salida actual: `1. boca-unidos  PJ 2  PTS 4  DG +3`.
- Supuesto: el CSV es válido y tiene al menos un partido.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | organizador de la liga | ver la tabla de posiciones al correr `python liga.py` | saber cómo va el torneo |

E2E de HU-1: corre `python liga.py` y verifica que la salida sigue mostrando `Fecha 1: 10 goles` y que muestra la tabla numerada, con `1. boca-unidos  PJ 2  PTS 4  DG +3` y `8. curupay  PJ 2  PTS 0  DG -3`.

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | el CSV de ejemplo | pido la tabla | la fila de boca-unidos es `(boca-unidos, 2, 1, 1, 0, 4, 1, 3, 4)` y la de alvear, con una derrota, es `(alvear, 2, 1, 0, 1, 1, 3, -2, 3)` |
| CA-2 | HU-1 | un CSV donde un equipo solo tiene partidos sin jugar | pido la tabla | ese equipo aparece con todos los valores en 0 y los demás no suman ese partido |
| CA-3 | HU-1 | el CSV de ejemplo | pido la tabla | los equipos salen en orden: boca-unidos, sportivo, camba-cua, mandiyu, alvear, boca, river, curupay |
| CA-4 | HU-1 | dos equipos empatados en pts, dg y gf | pido la tabla | salen en orden alfabético |

## Fuera de alcance
- Tabla hasta una fecha dada.
- Nombres largos de los equipos.
- CSV vacío o inválido.
