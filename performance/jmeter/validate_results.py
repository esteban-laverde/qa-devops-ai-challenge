"""Evalua resultados CSV/JTL de JMeter y aplica QG-05 y QG-06."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean

EXPECTED = 50
LABEL = "GET catalogo QA Store"


def evaluate(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"timeStamp", "elapsed", "label", "responseCode", "success", "threadName"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Faltan columnas obligatorias en el JTL")
        rows = list(reader)
    if not rows:
        raise ValueError("El JTL no contiene muestras")
    elapsed = [int(row["elapsed"]) for row in rows]
    starts = [int(row["timeStamp"]) for row in rows]
    if min(elapsed) < 0 or min(starts) <= 0:
        raise ValueError("Tiempos invalidos en el JTL")
    if any(row["success"].lower() not in {"true", "false"} for row in rows):
        raise ValueError("Indicador success invalido")
    if any(row["label"] != LABEL for row in rows):
        raise ValueError("El JTL contiene muestras de otro escenario")
    n = len(rows)
    failures = sum(row["success"].lower() != "true" or row["responseCode"] != "200" for row in rows)
    error_rate = failures / n
    avg = mean(elapsed)
    p95 = sorted(elapsed)[math.ceil(n * 0.95) - 1]
    duration = (max(t + e for t, e in zip(starts, elapsed)) - min(starts)) / 1000
    counts = {}
    for row in rows:
        key = row["threadName"]
        counts[key] = counts.get(key, 0) + 1
    gates = {
        "muestras_completas": n == EXPECTED and len(counts) == 10 and all(x == 5 for x in counts.values()),
        "QG-05_error_rate_lt_1pct": error_rate < 0.01,
        "QG-06_avg_lt_1000ms": avg < 1000,
        "QG-06_p95_lt_2000ms": p95 < 2000,
    }
    return {
        "resultado": "APROBADO" if all(gates.values()) else "RECHAZADO",
        "alcance": "API local simulada; no mide Demoblaze",
        "muestras": n, "usuarios": len(counts), "muestras_por_usuario": counts,
        "errores": failures, "error_pct": error_rate * 100,
        "promedio_ms": avg, "p95_ms": p95, "min_ms": min(elapsed), "max_ms": max(elapsed),
        "throughput_req_s": n / duration if duration > 0 else None,
        "p95_metodo": "rango mas cercano (ceil(0.95*n))",
        "controles": gates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jtl", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = evaluate(args.jtl)
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as exc:
        result = {"resultado": "RECHAZADO", "error": str(exc)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(result, ensure_ascii=True, indent=2)
    args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
    return 0 if result["resultado"] == "APROBADO" else 1


if __name__ == "__main__":
    raise SystemExit(main())
