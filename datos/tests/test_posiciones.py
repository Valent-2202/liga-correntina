from pathlib import Path

from liga import cargar, posiciones

ENCABEZADO = "fecha,local,visitante,goles_local,goles_visitante"


def escribir_csv(tmp_path: Path, *filas: str) -> Path:
    ruta = tmp_path / "partidos.csv"
    ruta.write_text("\n".join([ENCABEZADO, *filas]) + "\n", encoding="utf-8")
    return ruta


def test_ca1_calcula_estadisticas_y_puntos_por_equipo() -> None:
    tabla = posiciones(cargar())

    assert ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4) in tabla
    assert ("alvear", 2, 1, 0, 1, 1, 3, -2, 3) in tabla


def test_ca2_partidos_sin_jugar_no_suman_y_el_equipo_aparece_en_cero(tmp_path: Path) -> None:
    ruta = escribir_csv(tmp_path, "1,a,b,1,0", "2,a,c,,")

    tabla = posiciones(cargar(ruta))

    assert tabla == [
        ("a", 1, 1, 0, 0, 1, 0, 1, 3),
        ("c", 0, 0, 0, 0, 0, 0, 0, 0),
        ("b", 1, 0, 0, 1, 0, 1, -1, 0),
    ]


def test_ca3_ordena_por_puntos_diferencia_y_goles_a_favor() -> None:
    tabla = posiciones(cargar())

    equipos = list(zip(*tabla))[0]

    assert equipos == (
        "boca-unidos", "sportivo", "camba-cua", "mandiyu",
        "alvear", "boca", "river", "curupay",
    )


def test_ca4_empate_total_se_ordena_alfabeticamente(tmp_path: Path) -> None:
    ruta = escribir_csv(tmp_path, "1,zeta,alfa,1,1")

    tabla = posiciones(cargar(ruta))

    assert tabla == [
        ("alfa", 1, 0, 1, 0, 1, 1, 0, 1),
        ("zeta", 1, 0, 1, 0, 1, 1, 0, 1),
    ]
