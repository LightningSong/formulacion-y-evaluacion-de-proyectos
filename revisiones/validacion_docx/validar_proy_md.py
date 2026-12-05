# -*- coding: utf-8 -*-
"""Validador tecnico e integral del entregable PROY_Proyecto_Final.md."""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROY_MD = ROOT / "entregables" / "PROY_Proyecto_Final.md"
MC_JSON = ROOT / "revisiones" / "validacion_docx" / "montecarlo_proy_resultados.json"


def _github_slug(heading: str) -> str:
    txt = heading.strip().lower()
    out = []
    for ch in txt:
        if ch.isalnum() or ch in (" ", "-"):
            out.append(ch)
        elif unicodedata.category(ch).startswith("M"):
            out.append(ch)
    slug = "".join(out).replace(" ", "-")
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug


def main() -> int:
    text = PROY_MD.read_text(encoding="utf-8")
    mc = json.loads(MC_JSON.read_text(encoding="utf-8"))
    errors: list[str] = []

    # 1. Partes obligatorias y 6 criterios
    required_headings = [
        "## Carátula",
        "## Índice",
        "## 1. Introducción",
        "## 2. Criterio 1: Definición del Proyecto",
        "## 3. Criterio 2: Estudio de Mercado",
        "## 4. Criterio 3: Ingeniería y Organización del Proyecto",
        "## 5. Criterio 4: Análisis Económico y Financiero del Proyecto",
        "## 6. Criterio 5: Criterios de Evaluación y Ranking del Proyecto",
        "## 7. Criterio 6: Desarrollo de Riesgos y Simulación Monte Carlo",
        "## 8. Conclusiones",
        "## 9. Recomendaciones para la Empresa",
        "## 10. Bibliografía",
        "## 11. Anexos",
    ]
    for h in required_headings:
        if h not in text:
            errors.append(f"Falta encabezado obligatorio: {h}")

    # 2. Codigos de los 6 integrantes y docente
    for code in ["U21217384", "U21305064", "U20203480", "U18312364", "U18218148", "U18304644", "César Augusto Calero Rojas"]:
        if code not in text:
            errors.append(f"Falta dato de caratula verificado: {code}")

    # 3. Cifras deterministas clave de APF1, APF2 y APF3
    key_tokens = [
        "156,798.66", "441,834.96", "69.44 %", "1.1500", "1.96 años", "2.16 años",
        "440,396.86", "182,162.22", "-16,257.55", "-41,461.31", "0.9841",
        "182,089.53", "154,203.66", "34.64 %", "1.0581", "25,290.87", "91,863.56",
        "712.43", "30,242.35", "30,531.05", "20,362.01", "1,087.57",
        "10.0000", "8.7963", "8.4821", "1,122 minutos", "1,178 minutos", "1,148 minutos-persona",
        "57.14", "1,500.00", "1,623.00", "15,784.00", "548.00", "109.10",
        "-S/ 35,306.17", "+S/ 62,217.48", "organigrama_kaisen.png",
        "**Figura 1", "**Figura 2", "**Figura 3", "**Figura 4", "**Figura 5", "**Figura 6",
    ]
    for tok in key_tokens:
        if tok not in text:
            errors.append(f"Falta cifra APF verificada: {tok}")

    # 4. Cifras exactas de montecarlo_proy_resultados.json
    esc = mc["escenarios"]
    alt = mc["alternativa_recomendada_deterministica"]["con_plan_mix_base"]
    # La brecha se comunica como diferencia entre los dos importes publicados.
    p90_plan = Decimal(f"{esc['con_plan_12']['inv_p90']:.2f}")
    inv_plan = Decimal(f"{alt['inv_inicial']:.2f}")
    mc_checks = [
        f"{alt['inv_inicial']:,.2f}",
        f"{alt['van']:,.2f}",
        f"{alt['ir']:.2f}",
        f"{p90_plan - inv_plan:,.2f}",
        f"{esc['sin_plan_12']['van_mean']:,.2f}",
        f"{esc['con_plan_12']['van_mean']:,.2f}",
        f"{esc['sin_plan_15']['van_mean']:,.2f}",
        f"{esc['con_plan_15']['van_mean']:,.2f}",
        f"{esc['con_plan_sin_b2b_12']['van_mean']:,.2f}",
        f"{esc['con_plan_sin_b2b_12']['prob_van_pos']:.2f} %",
        f"{esc['sin_plan_12']['prob_van_pos']:.2f} %",
        f"{esc['con_plan_12']['prob_van_pos']:.2f} %",
        f"{esc['sin_plan_15']['prob_van_pos']:.2f} %",
        f"{esc['con_plan_15']['prob_van_pos']:.2f} %",
        f"{esc['con_plan_12']['van_percentiles']['P5']:,.2f}",
        f"{esc['sin_plan_12']['inv_p90']:,.2f}",
        f"{esc['con_plan_12']['inv_p90']:,.2f}",
        f"{mc['sensibilidad']['tornado'][0]['spearman_sin_plan']:+.3f}",
    ]
    for mtok in mc_checks:
        if mtok not in text:
            errors.append(f"Falta cifra exacta del JSON Monte Carlo: {mtok}")

    for muestra in mc["sensibilidad"]["muestras_auditables"]:
        v_sin = f"{muestra['sin_plan']['van_12']:,.2f}"
        v_con = f"{muestra['con_plan']['van_12']:,.2f}"
        if v_sin not in text or v_con not in text:
            errors.append(f"Falta fila auditable #{muestra['iteracion']}: {v_sin} / {v_con}")

    # 5. Imagenes existentes y enlaces internos validos
    imgs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
    if len(imgs) < 5:
        errors.append(f"Se esperan al menos 5 imagenes; encontradas: {len(imgs)}")
    for rel in imgs:
        p = (PROY_MD.parent / rel).resolve()
        if not p.exists():
            errors.append(f"Imagen no encontrada en disco: {rel} -> {p}")

    headings = re.findall(r"^#{1,6}\s+(.+)$", text, flags=re.M)
    slugs = {_github_slug(h) for h in headings}
    for anchor in re.findall(r"\]\(#([^)]+)\)", text):
        if anchor not in slugs:
            errors.append(f"Ancla interna rota en Indice: #{anchor}")

    # 6. Higiene tipografica y ausencia de filtraciones internas
    for bad_ch in ["\u2014", "\u2013", "\u2192"]:
        if bad_ch in text:
            errors.append(f"Caracter prohibido detectado ({repr(bad_ch)})")

    for leak in [r"\bBiblia\b", r"CONTROL_CORRECCIONES", r"PENDIENTES_VIGENTES", r"\bborrador\b", r"markdown"]:
        if re.search(leak, text, flags=re.IGNORECASE):
            errors.append(f"Filtracion de lenguaje interno detectada: {leak}")
    for stale in ["440,334.96", "90.88 %", "10,484.00", "9.35", "3.78"]:
        if stale in text:
            errors.append(f"Dato obsoleto detectado tras la correccion: {stale}")

    # 7. Presupuesto estimado de paginas en Word Arial 11 (meta <= 20 paginas)
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    prose_words = sum(
        len(b.split())
        for b in blocks
        if not b.startswith("|") and not b.startswith("#") and not b.startswith("```")
    )
    tbl_data_rows = len([l for l in text.splitlines() if l.strip().startswith("|") and not l.strip().startswith("| ---")])
    tbl_count = len(re.findall(r"^\*\*Tabla \d+", text, flags=re.M))
    est_pages = (prose_words / 440.0) + (tbl_data_rows * 0.036) + ((len(imgs) - 1) * 0.48) + 1.2

    print(f"=== VALIDACION PROY_Proyecto_Final.md ===")
    print(f"Palabras fuera de tablas/titulos: {prose_words}")
    print(f"Tablas: {tbl_count} ({tbl_data_rows} filas) | Imagenes: {len(imgs)}")
    print(f"Paginas estimadas preliminares (Arial 11 Word/PDF; verificacion exacta al exportar PDF): {est_pages:.2f}")
    if errors:
        print(f"FALLOS ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("OK: Controles estructurales, numericos y de enlaces.")
    if est_pages > 20:
        print("AVISO: La estimacion excede 20 paginas. Verificar la extension real al exportar.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
