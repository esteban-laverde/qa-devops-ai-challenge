"""Auditoria automatizada WCAG 2.1 A/AA. No confirma compras ni cambia el DOM auditado."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent
AXE = ROOT / "node_modules" / "axe-core" / "axe.min.js"
URL = "https://www.demoblaze.com/"
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]
PRODUCT = "Samsung galaxy s6"
CASES = [("ACC-001", "Pagina principal"), ("ACC-002", "Detalle de producto"),
         ("ACC-003", "Carrito con producto"), ("ACC-004", "Formulario de compra")]


def prepare(page, case_id):
    page.goto(URL, wait_until="domcontentloaded", timeout=45000)
    link = page.get_by_role("link", name=PRODUCT, exact=True)
    expect(link).to_be_visible(timeout=30000)
    if case_id == "ACC-001":
        return
    link.click()
    expect(page.locator("h2.name")).to_have_text(PRODUCT, timeout=30000)
    if case_id == "ACC-002":
        return
    alerts = []

    def accept_dialog(dialog):
        alerts.append(dialog.message)
        dialog.accept()

    page.on("dialog", accept_dialog)
    # Esperar la respuesta de alta antes de navegar, sin repetir la operacion.
    with page.expect_response(lambda r: "/addtocart" in r.url and r.request.method == "POST", timeout=30000) as pending:
        page.get_by_role("link", name="Add to cart", exact=True).click()
    response = pending.value
    if not response.ok:
        raise RuntimeError(f"Alta en carrito: HTTP {response.status}")
    # El dialogo se acepta automaticamente; confirmar el resultado en la UI del carrito.
    page.locator("#cartur").click()
    expect(page.locator("#tbodyid tr td:nth-child(2)").filter(has_text=PRODUCT)).to_be_visible(timeout=30000)
    if case_id == "ACC-003":
        return
    page.get_by_role("button", name="Place Order", exact=True).click()
    expect(page.locator("#orderModal")).to_be_visible(timeout=15000)
    expect(page.locator("#orderModal #name")).to_be_visible(timeout=15000)
    # No ingresar datos personales ni presionar Purchase.


def scan(page):
    page.add_script_tag(path=str(AXE))
    return page.evaluate("""async tags => await axe.run(document, {
      runOnly: {type: 'tag', values: tags}
    })""", TAGS)


def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def build_summary(cases):
    totals = Counter()
    for case in cases:
        totals.update(case.get("violaciones_por_impacto", {}))
    completed = sum(c["estado"] == "EVALUADO" for c in cases)
    complete = len(cases) == len(CASES) and completed == len(CASES)
    status = "INCOMPLETO" if not complete else ("RECHAZADO" if totals["critical"] else "APROBADO")
    return {"fecha_utc": datetime.now(timezone.utc).isoformat(), "aplicacion": URL,
            "estandar": "WCAG 2.1 A/AA (reglas automatizables)", "tags": TAGS,
            "quality_gate": "QG-08", "resultado": status,
            "escenarios_previstos": len(CASES), "escenarios_evaluados": completed,
            "violaciones_por_impacto": dict(totals), "violaciones_criticas": totals["critical"],
            "controles": {"cuatro_escenarios_evaluados": complete, "cero_violaciones_criticas": complete and totals["critical"] == 0},
            "nota": "Conteo de reglas incumplidas por escenario, no de defectos unicos. No constituye certificacion WCAG.",
            "escenarios": cases}


def make_html(summary, out):
    def e(x):
        return escape(str(x))
    rows = []
    sections = []
    for case in summary["escenarios"]:
        cid = case["id"]
        rows.append(f'<tr><td>{e(cid)}</td><td>{e(case["pantalla"])}</td><td>{e(case["estado"])}</td><td>{e(case.get("violaciones_por_impacto", {}))}</td><td><a href="{e(cid)}.json">JSON</a></td></tr>' if case["estado"] == "EVALUADO" else f'<tr><td>{e(cid)}</td><td>{e(case["pantalla"])}</td><td colspan="3">{e(case.get("error", "Error"))}</td></tr>')
        if case["estado"] != "EVALUADO":
            continue
        report = json.loads((out / f"{cid}.json").read_text(encoding="utf-8"))
        details = []
        for violation in report["violations"]:
            nodes = "".join(f'<li><code>{e(node.get("target"))}</code> — {e(node.get("failureSummary", ""))}</li>' for node in violation.get("nodes", []))
            details.append(f'<h3>{e(violation["id"])} · {e(violation.get("impact"))}</h3><p>{e(violation["help"])} — {e(violation["description"])}</p><p><a href="{e(violation["helpUrl"])}">Referencia de axe-core</a></p><ul>{nodes}</ul>')
        sections.append(f'<section><h2>{e(cid)} — {e(case["pantalla"])}</h2><p><a href="{e(cid)}.png">Captura de pantalla</a> · Revisiones manuales sugeridas: {e(case["revisiones_manuales"])}</p>{"".join(details) or "<p>Sin violaciones automatizadas detectadas.</p>"}</section>')
    html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>QA Store | Accesibilidad</title><style>body{{font:16px/1.5 system-ui;color:#142c4e;max-width:1100px;margin:40px auto;padding:0 20px}}table{{border-collapse:collapse;width:100%}}td,th{{padding:12px;text-align:left;border-bottom:1px solid #ccd5df}}th{{background:#142c4e;color:white}}h1,h2{{border-bottom:2px solid #12a9b7;padding-bottom:8px}}section{{margin-top:30px}}code{{overflow-wrap:anywhere}}a{{color:#075f99}}</style></head><body><h1>QA Store | Auditoria de accesibilidad</h1><p>QG-08: <strong>{e(summary['resultado'])}</strong> · Escenarios evaluados: {summary['escenarios_evaluados']}/4 · Violaciones criticas: {summary['violaciones_criticas']}</p><p>{e(summary['nota'])}</p><table><thead><tr><th>ID</th><th>Pantalla</th><th>Estado</th><th>Impactos</th><th>Evidencia</th></tr></thead><tbody>{''.join(rows)}</tbody></table>{''.join(sections)}<p>Las revisiones manuales pendientes (incomplete de axe-core) estan en los JSON originales. La auditoria automatizada no reemplaza las pruebas con teclado y lector de pantalla.</p></body></html>'''
    (out / "reporte-accesibilidad.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    if not AXE.is_file():
        print("Falta axe-core. Ejecutar npm install en accessibility.")
        return 2
    cases = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for cid, name in CASES:
                entry = {"id": cid, "pantalla": name, "estado": "ERROR"}
                context = browser.new_context(viewport={"width": 1440, "height": 900}, locale="en-US")
                page = context.new_page()
                try:
                    prepare(page, cid)
                    page.screenshot(path=str(out / f"{cid}.png"), full_page=True, animations="disabled", timeout=30000)
                    result = scan(page)
                    if result.get("testEngine", {}).get("version") != "4.10.3":
                        raise RuntimeError("Version de axe-core inesperada")
                    if not result.get("passes") and not result.get("violations") and not result.get("incomplete"):
                        raise RuntimeError("axe-core no devolvio reglas evaluadas")
                    save_json(out / f"{cid}.json", result)
                    impacts = Counter(v.get("impact") or "sin_clasificar" for v in result["violations"])
                    entry.update(estado="EVALUADO", url=page.url, axe_version=result["testEngine"]["version"],
                                 violaciones_por_impacto=dict(impacts), reglas_aprobadas=len(result["passes"]),
                                 revisiones_manuales=len(result["incomplete"]),
                                 reglas_no_aplicables=len(result["inapplicable"]))
                    print(f"{cid} {name}: {dict(impacts)}; revisiones manuales: {entry['revisiones_manuales']}", flush=True)
                except Exception as exc:
                    entry["error"] = str(exc)
                    print(f"{cid} ERROR: {exc}", flush=True)
                    try:
                        page.screenshot(path=str(out / f"{cid}-error.png"), timeout=10000)
                    except Exception:
                        pass
                finally:
                    cases.append(entry)
                    context.close()
        finally:
            browser.close()
    summary = build_summary(cases)
    save_json(out / "quality-gates.json", summary)
    make_html(summary, out)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return {"APROBADO": 0, "RECHAZADO": 1, "INCOMPLETO": 2}[summary["resultado"]]


if __name__ == "__main__":
    raise SystemExit(main())
