WITH puntos AS (
  SELECT 3 AS victoria, 1 AS empate
),
lados AS (
  SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc,
    goles_local IS NOT NULL AND goles_visitante IS NOT NULL AS jugado
  FROM partidos
  UNION ALL
  SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc,
    goles_local IS NOT NULL AND goles_visitante IS NOT NULL AS jugado
  FROM partidos
),
tabla AS (
  SELECT equipo AS equipo, SUM(jugado) AS pj, SUM(jugado AND gf > gc) AS pg,
    SUM(jugado AND gf = gc) AS pe, SUM(jugado AND gf < gc) AS pp,
    SUM(CASE WHEN jugado THEN gf ELSE 0 END) AS gf, SUM(CASE WHEN jugado THEN gc ELSE 0 END) AS gc
  FROM lados
  GROUP BY equipo
)
SELECT t.equipo AS equipo, t.pj AS pj, t.pg AS pg, t.pe AS pe, t.pp AS pp, t.gf AS gf, t.gc AS gc,
  t.gf - t.gc AS dg, t.pg * p.victoria + t.pe * p.empate AS pts
FROM tabla AS t
CROSS JOIN puntos AS p
ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC;
