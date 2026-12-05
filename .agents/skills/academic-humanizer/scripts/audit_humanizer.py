#!/usr/bin/env python3
"""Auditor estilométrico y editorial para la skill academic-humanizer (v4.0).

Evalúa archivos .docx, .md o .txt frente a las métricas calibradas con el benchmark
oficial <10% IA en Turnitin (Avance3), verificando tanto señales de generación sintética
como coloquialismos o erratas que afectan la calificación académica.
"""

import os
import re
import statistics
import sys
import zipfile
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

LLM_BLACKLIST = [
    r"en la era de",
    r"en el panorama actual",
    r"hoy en día",
    r"en el mundo contemporáneo",
    r"frente a ello",
    r"dentro de esta dinámica",
    r"paralelamente,\s*a nivel científico",
    r"sientan las bases",
    r"sinérgic[oa]",
    r"rol protagónico",
    r"oportunidad de vanguardia",
    r"desfase temporal",
    r"brecha marcada",
    r"paradigma reactivo",
    r"cajas negras probabilísticas",
    r"piedra angular",
    r"holístic[oa]",
    r"cabe destacar que",
    r"cabe señalar que",
]

COLLOQUIAL_AND_TYPO_BLACKLIST = [
    (r"\bpero ojo\b", "Coloquialismo ('pero ojo')"),
    (r"\bojo porque\b", "Coloquialismo ('ojo porque')"),
    (r"\bpara darse una idea\b", "Coloquialismo ('para darse una idea')"),
    (r"\bcomo nosotros\b", "Apelación conversacional ('como nosotros')"),
    (r"\bnos dimos cuenta\b", "Giro conversacional ('nos dimos cuenta')"),
    (r"\bcomo veremos\b", "Giro informal ('como veremos')"),
    (r"\bobviamente\b", "Adverbio coloquial ('obviamente')"),
    (r"\bes todo lo contrario\b", "Giro coloquial ('es todo lo contrario')"),
    (r"\bdesiciones\b", "Errata ortográfica ('desiciones' -> 'decisiones')"),
    (r"\btoma decisiones\b", "Omisión preposicional ('toma decisiones' -> 'toma de decisiones')"),
    (r"\baprendizaje autónomo\b", "Error terminológico ('aprendizaje autónomo' -> 'aprendizaje automático')"),
    (r"\ba la reanálisis\b|\bde la reanálisis\b", "Discordancia de género ('la reanálisis' -> 'el reanálisis')"),
    (r"\binvestigacion\b", "Falta de tilde ('investigacion' -> 'investigación')"),
    (r"\baqui\b", "Falta de tilde ('aqui' -> 'aquí')"),
]


def load_content(path: str):
    ext = os.path.splitext(path)[1].lower()
    paras = []
    tbl_words = 0
    ref_words = 0

    if ext == ".docx":
        with zipfile.ZipFile(path) as z:
            root = ET.fromstring(z.read("word/document.xml"))
        body = root.find(f"{W}body")
        for elem in body:
            tag = elem.tag.split("}")[-1]
            if tag == "p":
                txt = "".join(t.text for t in elem.iter(f"{W}t") if t.text).strip()
                if not txt:
                    continue
                if re.match(r"^\[\d+\]\s", txt):
                    ref_words += len(txt.split())
                else:
                    paras.append(txt)
            elif tag == "tbl":
                for r in elem.findall(f".//{W}tr"):
                    for c in r.findall(f".//{W}tc"):
                        ct = "".join(t.text for t in c.iter(f"{W}t") if t.text).strip()
                        if ct:
                            tbl_words += len(ct.split())
    else:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
        for block in re.split(r"\n\s*\n", raw):
            b = block.strip()
            if not b:
                continue
            if b.startswith("|") and "|" in b[1:]:
                tbl_words += len(re.findall(r"\b\w+\b", b))
            elif re.match(r"^\[\d+\]\s", b):
                ref_words += len(b.split())
            elif not b.startswith("#") and not b.startswith("```"):
                paras.append(re.sub(r"\s+", " ", b))

    return paras, tbl_words, ref_words


def audit_file(path: str):
    if not os.path.exists(path):
        print(f"[ERROR] Archivo no encontrado: {path}")
        sys.exit(1)

    paras, tbl_words, ref_words = load_content(path)
    prose = [
        p
        for p in paras
        if len(p) > 120
        and '"employee turnover" OR' not in p
        and not p.startswith("Predictive Models")
        and not p.startswith("Modelos predictivos")
    ]

    if not prose:
        print("[WARN] No se detectaron párrafos narrativos (>120 caracteres) para auditar.")
        sys.exit(0)

    full_prose = " ".join(prose)
    all_non_ref_text = " ".join(paras)
    prose_words = re.findall(r"\b\w+\b", full_prose.lower())
    sents = [
        s.strip()
        for p in prose
        for s in re.split(r"(?<=[.?!])\s+", p)
        if len(s.strip().split()) >= 2
    ]
    sent_lens = [len(s.split()) for s in sents]

    mean_len = statistics.mean(sent_lens)
    std_len = statistics.pstdev(sent_lens) if len(sent_lens) > 1 else 0.0
    cv = std_len / mean_len if mean_len else 0.0

    se_verb = len(re.findall(r"\bse\s+[a-záéíóúñ]{3,}", full_prose.lower()))
    prep_starts = sum(
        1
        for s in sents
        if re.match(
            r"^(En|Para|Al|Con|A|Desde|Mediante|Tras|Sobre|Dentro|Durante|Sin|Pese|Bajo|De)\b",
            s,
        )
    )
    em_dashes = full_prose.count("—") + full_prose.count("–")
    arrows = full_prose.count("→")
    semicolons = full_prose.count(";")

    study_ids = len(re.findall(r"\bE\d{2}\b", full_prose))
    ieee_cites = len(re.findall(r"\[\d+\]", full_prose))
    numbers = len(re.findall(r"\b\d+(?:[.,]\d+)?%?\b", full_prose))
    cap_authors = len(re.findall(r"\b[A-ZÁÉÍÓÚÜ][a-záéíóúüăşţ]+\s+(?:y\s+[A-ZÁÉÍÓÚÜ][a-záéíóúü]+|et\s+al\.)", full_prose))
    anchors_per_sent = (study_ids + ieee_cites + numbers + cap_authors) / len(sents)

    epistemic_limits = len(
        re.findall(
            r"\b(?:no\s+\w+|sin\s+\w+|pendiente\w*|provisional\w*|incomplet\w*|límite\w*|limit\w*)\b",
            full_prose.lower(),
        )
    )
    hypotactic_links = len(
        re.findall(
            r",\s*(?:ya que|puesto que|por lo que|aunque|mientras|además|por ello|pero|pues)\b",
            full_prose.lower(),
        )
    )

    llm_hits = [pat for pat in LLM_BLACKLIST if re.search(pat, all_non_ref_text, flags=re.IGNORECASE)]
    editorial_hits = [
        label
        for pat, label in COLLOQUIAL_AND_TYPO_BLACKLIST
        if re.search(pat, all_non_ref_text, flags=re.IGNORECASE)
    ]

    non_ref_total = max(1, sum(len(p.split()) for p in paras) + tbl_words)
    tbl_share = 100.0 * tbl_words / non_ref_total

    print(f"=== AUDITORÍA ACADEMIC-HUMANIZER v4.0: {os.path.basename(path)} ===")
    print(f"Párrafos narrativos: {len(prose)} | Oraciones: {len(sents)} | Palabras en prosa: {len(prose_words)}")
    print(f"Proporción en tablas nativas (sin refs): {tbl_share:.1f}% ({tbl_words}/{non_ref_total} palabras)")
    print("-" * 72)
    print(f"[{'OK' if cv >= 0.55 else 'ALERTA'}] Burstiness CV = {cv:.2f} (media={mean_len:.1f}, std={std_len:.1f}, min={min(sent_lens)}, max={max(sent_lens)}) [Meta >= 0.55]")
    print(f"[{'OK' if em_dashes == 0 and arrows == 0 else 'ALERTA'}] Higiene ASCII: rayas (—/–) = {em_dashes}, flechas (→) = {arrows} [Meta = 0]")
    print(f"[{'OK' if semicolons / len(sents) <= 0.08 else 'ALERTA'}] Punto y coma (;): {semicolons} ({semicolons/len(sents):.2f}/oración) [Meta <= 0.08]")
    print(f"[{'OK' if prep_starts / len(sents) <= 0.15 else 'ALERTA'}] Inicios preposicionales: {prep_starts}/{len(sents)} ({100*prep_starts/len(sents):.1f}%) [Meta <= 15%]")
    print(f"[INFO] Pasiva refleja ('se + verbo'): {se_verb} ({se_verb/len(sents):.2f}/oración) [Modo Impersonal <= 0.42 | Modo Activo <= 0.12]")
    print(f"[{'OK' if anchors_per_sent >= 1.20 else 'WARN'}] Densidad de anclas factuales: {anchors_per_sent:.2f}/oración (E-IDs={study_ids}, citas={ieee_cites}, cifras={numbers}, autores={cap_authors}) [Meta >= 1.20]")
    print(f"[INFO] Límites epistémicos: {epistemic_limits/len(sents):.2f}/oración | Nexos hipotácticos: {hypotactic_links}")
    print(f"[{'OK' if not llm_hits else 'FALLO'}] Clichés sintéticos de LLM detectados: {len(llm_hits)} -> {llm_hits}")
    print(f"[{'OK' if not editorial_hits else 'ALERTA RÚBRICA'}] Coloquialismos o erratas académicas: {len(editorial_hits)}")
    for hit in editorial_hits:
        print(f"   - {hit}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python audit_humanizer.py <ruta_archivo.docx|.md|.txt>")
        sys.exit(1)
    audit_file(sys.argv[1])
