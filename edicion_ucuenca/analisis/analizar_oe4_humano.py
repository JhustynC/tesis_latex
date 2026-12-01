"""Resume dos devoluciones completas de OE4 y, opcionalmente, el juez y un avance.

Requiere openpyxl. Recibe rutas a los originales reservados y la clave A/B.
No modifica los formularios ni muestra nombres, notas ni identificadores de ficha.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from statistics import median
from zipfile import ZipFile

from openpyxl import load_workbook


CRITERIA = ("coherencia", "completitud", "claridad", "verificabilidad", "traza")
CRITERIOS_JUEZ = ("Coherencia", "Completitud individual", "Claridad", "Verificabilidad",
                  "Pertinencia de la traza")
RUTA_JUEZ = "evaluacion_complementaria_oe4/ejecucion_01/resultados_llm_oe4.json"
GLOBAL = ("coherencia_alcance", "completitud_conjunto", "consistencia_conjunto")
EXPECTED = Counter({("M0", "RF"): 10, ("M0", "RNF"): 7, ("M0", "HU"): 3,
                    ("T1", "RF"): 24, ("T1", "RNF"): 19, ("T1", "HU"): 20})


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valid_score(value):
    return type(value) in (int, float) and value in (1, 2, 3, 4)


def read_form(path, mapping, complete=True):
    book = load_workbook(path, read_only=True, data_only=False, keep_links=False)
    try:
        rows = {}
        artifact_rows = book["Artefactos"].iter_rows(min_row=8, max_col=9, values_only=True)
        for group, code, kind, *values in artifact_rows:
            if all(value is None for value in (group, code, kind, *values)):
                continue
            require(group in mapping and kind in ("RF", "RNF", "HU"), "Conjunto o tipo inesperado")
            require(isinstance(code, str) and code.startswith(f"{group}-{kind}-"),
                    "Código de ficha incompatible con su conjunto y tipo")
            key = (mapping[group], kind, code)
            require(key not in rows, "Ficha duplicada")
            scores = values[:5]
            require(all(valid_score(v) or (v is None and not complete) for v in scores),
                    "Puntuación fuera de escala o dato faltante en una devolución completa")
            rows[key] = tuple(int(v) if v is not None else None for v in scores)
        require(Counter(key[:2] for key in rows) == EXPECTED, "No coincide el inventario esperado")
        sets = {}
        for row in book["Conjuntos"].iter_rows(min_row=8, max_row=9, max_col=5, values_only=True):
            group, *values, summary = row
            if group is None and all(v is None for v in row):
                continue
            require(group in mapping and mapping[group] not in sets, "Fila de conjunto no válida")
            require(not complete or (all(valid_score(v) for v in values) and str(summary or "").strip()),
                    "Falta una puntuación o la síntesis cualitativa del conjunto")
            sets[mapping[group]] = dict(zip(GLOBAL, values))
        require(not complete or set(sets) == set(mapping.values()), "Falta la síntesis de un conjunto")
        findings = sum(any(v is not None for v in row)
                       for row in book["Hallazgos"].iter_rows(min_row=8, max_col=6, values_only=True))
        return rows, sets, findings
    finally:
        book.close()


def kappa_linear(left, right):
    """Usa desacuerdos absolutos; la normalización por 3 se cancela."""
    require(len(left) == len(right) and len(left) > 0, "No hay unidades emparejadas")
    m, n = Counter(left), Counter(right)
    observed = sum(abs(a - b) for a, b in zip(left, right))
    expected_sum = sum(abs(a - b) * m[a] * n[b] for a in m for b in n)
    return None if expected_sum == 0 else Fraction(1) - Fraction(observed * len(left), expected_sum)


def read_judge(path, inventory):
    with ZipFile(path) as archive:
        payload = json.loads(archive.read(RUTA_JUEZ))
    scores = payload["puntuaciones_fichas"]
    require(set(scores) == {key[2] for key in inventory},
            "El juez no tiene el mismo inventario de fichas que los revisores")
    result = {}
    for key in inventory:
        entries = scores[key[2]]
        by_criterion = {entry["criterio"]: entry["nota"] for entry in entries}
        by_criterion = {criterion: int(score) if score in ("1", "2", "3", "4") else score
                        for criterion, score in by_criterion.items()}
        require(len(entries) == len(CRITERIOS_JUEZ) and set(by_criterion) == set(CRITERIOS_JUEZ)
                and all(valid_score(v) for v in by_criterion.values()),
                "Criterios repetidos, ausentes o fuera de escala en el juez")
        result[key] = tuple(int(by_criterion[c]) for c in CRITERIOS_JUEZ)
    return result


def agreement(left, right):
    require(left.keys() == right.keys(), "El par no calificó las mismas fichas")
    result = {}
    for i, criterion in enumerate(CRITERIA):
        result[criterion] = {}
        for group in ("total", "M0", "T1"):
            paired = [(left[k][i], right[k][i])
                      for k in sorted(left) if group == "total" or k[0] == group]
            x, y = zip(*paired)
            kappa = kappa_linear(x, y)
            result[criterion][group] = {
                "n": len(paired), "kappa_lineal": round(float(kappa), 6) if kappa is not None else None,
                "exactos": sum(a == b for a, b in paired),
                "diferencia_de_dos_o_mas": sum(abs(a - b) >= 2 for a, b in paired)}
    return result


def descriptives(rows):
    result = {}
    for condition in ("M0", "T1"):
        for kind in ("todos", "RF", "RNF", "HU"):
            selected = [v for k, v in rows.items() if k[0] == condition and (kind == "todos" or k[1] == kind)]
            result[f"{condition}/{kind}"] = {}
            for criterion, values in zip(CRITERIA, zip(*selected)):
                scores = [v for v in values if v is not None]
                result[f"{condition}/{kind}"][criterion] = (
                    {"n": len(scores), "mediana": median(scores),
                     "frecuencias_1_a_4": [scores.count(i) for i in range(1, 5)]} if scores else None)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clave", type=Path)
    p.add_argument("primero", type=Path)
    p.add_argument("segundo", type=Path)
    p.add_argument("--avance", type=Path)
    p.add_argument("--juez", type=Path, help="ZIP de continuidad con la corrida 01 del juez LLM")
    args = p.parse_args()
    data = json.loads(args.clave.read_text(encoding="utf-8-sig"))
    mapping = data["clave"]
    require(set(mapping) == {"A", "B"} and set(mapping.values()) == {"M0", "T1"}, "Clave inválida")
    a, sa, fa = read_form(args.primero, mapping)
    b, sb, fb = read_form(args.segundo, mapping)
    output = {"descriptivos": [descriptives(a), descriptives(b)], "conjuntos": [sa, sb],
              "hallazgos_registrados": [fa, fb], "acuerdo": agreement(a, b)}
    if args.juez:
        judge = read_judge(args.juez, a)
        output["concordancia_exploratoria"] = {
            "primero_juez": agreement(a, judge), "segundo_juez": agreement(b, judge)}
    if args.avance:
        c, _, _ = read_form(args.avance, mapping, complete=False)
        require(c.keys() == a.keys(), "El avance no corresponde a las mismas fichas")
        observed = Counter(k[:2] for k, v in c.items() if any(x is not None for x in v))
        output["avance"] = {"fichas": {"/".join(k): v for k, v in sorted(observed.items())},
                            "puntuaciones": sum(x is not None for v in c.values() for x in v)}
    print(json.dumps(output, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
