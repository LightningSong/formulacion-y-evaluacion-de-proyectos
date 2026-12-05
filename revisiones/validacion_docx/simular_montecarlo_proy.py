# -*- coding: utf-8 -*-
"""Simulacion de Monte Carlo y verificacion deterministica para KAISEN S.A.C. (PROY)."""

from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "revisiones" / "validacion_docx" / "montecarlo_proy_resultados.json"
FIG_DIR = ROOT / "entregables" / "figuras_proy"
FIG_DIST = FIG_DIR / "montecarlo_van_distribucion.png"
FIG_TORNADO = FIG_DIR / "montecarlo_tornado_sensibilidad.png"

# Constantes estructurales del proyecto KAISEN (APF2 y APF3)
BASE_DEMANDA_ANUAL = np.array([360.0, 480.0, 600.0, 600.0, 600.0])  # 30, 40, 50, 50, 50 u/mes
BASE_PRECIO = 1800.0
BASE_MAT = 609.00
BASE_ELEC_U = 10.43
BASE_COM_GAR_INC = 93.00  # 50 comision + 25 garantia + 18 incobrabilidad
BASE_CF_CAJA_M = 30242.35
BASE_CF_LUZ_M = 602.10  # Luz fija base estimada de servicio electrico administrativo/planta (+10% = +60.21 en APF3)
BASE_MAQ_10 = 14380.00
BASE_MESAS_RACKS = 3586.62
BASE_MOBILIARIO = 1880.00
BASE_INFORMATICA = 4500.00
BASE_INSTALACIONES = 2904.55
BASE_INTANG_ESTUDIOS_PROMO = 4101.20
BASE_PERMISOS_SST = 3754.00
BASE_GARANTIAS = 13000.00
BASE_IGV_NO_MAQ_GRAVADO = 36848.32 - 14380.00  # Base gravada distinta de maquinaria base (mesas/instal/etc.)
UIT = 5500.0
TOPE_RMT_10 = 15.0 * UIT  # S/ 82,500.00


def _inv_triang(u: np.ndarray, low: float, mode: float, high: float) -> np.ndarray:
    """Invertir CDF de distribucion triangular vectorizada."""
    if high == low:
        return np.full_like(u, low, dtype=float)
    fc = (mode - low) / (high - low)
    left = u < fc
    out = np.empty_like(u, dtype=float)
    out[left] = low + np.sqrt(u[left] * (high - low) * (mode - low))
    out[~left] = high - np.sqrt((1.0 - u[~left]) * (high - low) * (high - mode))
    return out


def eval_kaisen_fce(
    *,
    demanda_anual: np.ndarray,
    precio_b2c: float = BASE_PRECIO,
    mat_u: float = BASE_MAT,
    elec_u: float = BASE_ELEC_U,
    com_gar_inc: float = BASE_COM_GAR_INC,
    pma_ahorro_u: float = 0.0,
    cf_caja_m: float = BASE_CF_CAJA_M,
    mach_mult: float = 1.0,
    perm_mult: float = 1.0,
    marcha_meses: float = 1.0,
    impl_extra: float = 0.0,
    b2b_anual: np.ndarray | None = None,
    precio_b2b: float = 1710.0,
    cvu_b2b_delta: float = -48.0,  # ahorro comision (50->20 = -30) e incobrabilidad (18->0 = -18)
    cok: float = 0.12,
    cap_trab_unidades_base: float = 50.0,
) -> dict[str, float | list[float]]:
    """Evaluar flujo de caja economico anual exacto de KAISEN (metodologia APF3)."""
    maq_actual = BASE_MAQ_10 * mach_mult
    maq_block = maq_actual + BASE_MESAS_RACKS
    tangibles = maq_block + BASE_MOBILIARIO + BASE_INFORMATICA + BASE_INSTALACIONES

    dep_cont = (
        maq_block * 0.90 / 8.0
        + BASE_MOBILIARIO * 0.90 / 10.0
        + BASE_INFORMATICA * 0.90 / 4.0
        + BASE_INSTALACIONES * 0.90 / 10.0
    )
    dep_ded = (
        maq_block * 0.10
        + BASE_MOBILIARIO * 0.90 / 10.0
        + BASE_INFORMATICA * 0.90 / 4.0
        + BASE_INSTALACIONES * 0.90 / 10.0
    )
    exceso_dep = dep_cont - dep_ded
    rescate_y5 = (maq_block + BASE_MOBILIARIO + BASE_INSTALACIONES) * 0.10

    perm_sst = BASE_PERMISOS_SST * perm_mult
    lote_piloto = 5.0 * (mat_u + elec_u)
    marcha_blanca = marcha_meses * (cf_caja_m - 330.00 - 209.10)
    preoperativos = BASE_INTANG_ESTUDIOS_PROMO + perm_sst + impl_extra + lote_piloto + marcha_blanca
    imprevistos = 0.05 * (tangibles + preoperativos)

    cvu_b2c = mat_u + elec_u + com_gar_inc - pma_ahorro_u
    cap_trabajo = cap_trab_unidades_base * cvu_b2c + cf_caja_m

    # Base gravada IGV para credito fiscal recuperado en Ano 1 (consistente con APF3 Tabla 5, 7 y Anexo C)
    delta_piloto = lote_piloto - 5.0 * (BASE_MAT + BASE_ELEC_U)
    delta_cap_sst_gravada = 2800.00 * (perm_mult - 1.0)
    base_gravada = maq_actual + BASE_IGV_NO_MAQ_GRAVADO + delta_cap_sst_gravada + delta_piloto + impl_extra
    igv_temporal = 0.18 * base_gravada

    inv_inicial = tangibles + preoperativos + imprevistos + cap_trabajo + BASE_GARANTIAS + igv_temporal

    b2b_arr = np.zeros(5, dtype=float) if b2b_anual is None else b2b_anual
    cvu_b2b = cvu_b2c + cvu_b2b_delta

    ventas_anual = demanda_anual * precio_b2c + b2b_arr * precio_b2b
    cv_anual = demanda_anual * cvu_b2c + b2b_arr * cvu_b2b
    cf_caja_anual = 12.0 * cf_caja_m
    ebitda = ventas_anual - cv_anual - cf_caja_anual

    # Tributacion RMT (10% hasta 15 UIT, 29.5% exceso), sistema A de arrastre de perdidas y 1% PAC
    perdida_arrastre = 0.0
    saldo_favor_pac = 0.0
    imp_pagado = np.zeros(5, dtype=float)
    for t in range(5):
        uai = ebitda[t] - dep_cont
        renta_antes_comp = uai + exceso_dep
        if renta_antes_comp < 0:
            perdida_arrastre += -renta_antes_comp
            renta_imponible = 0.0
        else:
            comp = min(perdida_arrastre, renta_antes_comp)
            perdida_arrastre -= comp
            renta_imponible = renta_antes_comp - comp

        if renta_imponible <= 0:
            ir_causado = 0.0
        elif renta_imponible <= TOPE_RMT_10:
            ir_causado = 0.10 * renta_imponible
        else:
            ir_causado = 0.10 * TOPE_RMT_10 + 0.295 * (renta_imponible - TOPE_RMT_10)

        pac_min = 0.01 * ventas_anual[t]
        pago_necesario = max(0.0, ir_causado - saldo_favor_pac)
        if pac_min >= pago_necesario:
            pago_caja = pac_min
            saldo_favor_pac = saldo_favor_pac + pac_min - ir_causado
        else:
            pago_caja = pago_necesario
            saldo_favor_pac = 0.0
        imp_pagado[t] = pago_caja

    inv_op = np.array([igv_temporal, 0.0, 0.0, -BASE_INFORMATICA, cap_trabajo + BASE_GARANTIAS + rescate_y5])
    fce_1_5 = ebitda - imp_pagado + inv_op
    fce = np.concatenate(([-inv_inicial], fce_1_5))

    factores = np.array([(1.0 + cok) ** t for t in range(6)])
    vp_flujos = fce / factores
    van = float(np.sum(vp_flujos))

    # TIR mediante biseccion robusta si hay cambio de signo
    tir = float("nan")
    if fce[0] < 0 and np.sum(fce[1:]) > 0:
        lo, hi = -0.95, 3.00
        f_lo = float(np.sum(fce / ((1.0 + lo) ** np.arange(6))))
        f_hi = float(np.sum(fce / ((1.0 + hi) ** np.arange(6))))
        if f_lo * f_hi <= 0:
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                f_mid = float(np.sum(fce / ((1.0 + mid) ** np.arange(6))))
                if f_mid > 0:
                    lo = mid
                else:
                    hi = mid
            tir = 0.5 * (lo + hi)

    # Relacion Beneficio / Costo economica: VP(ingresos + recup.) / VP(inv + costos + imp)
    ingresos_brutos = ventas_anual + np.array([igv_temporal, 0.0, 0.0, 0.0, cap_trabajo + BASE_GARANTIAS + rescate_y5])
    egresos_brutos = cv_anual + cf_caja_anual + imp_pagado + np.array([0.0, 0.0, 0.0, BASE_INFORMATICA, 0.0])
    vp_ing = float(np.sum(ingresos_brutos / factores[1:]))
    vp_egr = inv_inicial + float(np.sum(egresos_brutos / factores[1:]))
    cb = vp_ing / vp_egr

    return {
        "inv_inicial": float(inv_inicial),
        "cap_trabajo": float(cap_trabajo),
        "fce": [float(round(x, 2)) for x in fce],
        "van": float(van),
        "tir": float(tir) if not math.isnan(tir) else float("nan"),
        "cb": float(cb),
    }


def verificar_deterministico() -> dict[str, dict]:
    """Comprobar que el motor reproduce exactamente APF3 Base, Adverso y Mitigado."""
    base = eval_kaisen_fce(demanda_anual=BASE_DEMANDA_ANUAL, cok=0.12)
    adverso = eval_kaisen_fce(
        demanda_anual=0.80 * BASE_DEMANDA_ANUAL,
        mat_u=700.35,
        elec_u=11.47,
        cf_caja_m=30302.56,
        mach_mult=1.20,
        perm_mult=1.20,
        marcha_meses=1.50,
        cok=0.15,
    )
    mitigado = eval_kaisen_fce(
        demanda_anual=0.80 * BASE_DEMANDA_ANUAL,
        mat_u=681.62,
        elec_u=11.47,
        com_gar_inc=50.0 + 17.50 + 18.0,
        pma_ahorro_u=9.82,
        cf_caja_m=30302.56,
        mach_mult=1.20,
        perm_mult=1.20,
        marcha_meses=1.50,
        impl_extra=1500.00,
        b2b_anual=np.array([36.0, 48.0, 60.0, 60.0, 60.0]),
        cok=0.15,
    )

    assert abs(base["inv_inicial"] - 156798.66) <= 0.02, base
    assert abs(base["van"] - 441834.96) <= 0.05, base
    assert abs(base["tir"] - 0.6944) <= 0.0005, base
    assert abs(base["cb"] - 1.1500) <= 0.0002, base

    assert abs(adverso["inv_inicial"] - 182162.22) <= 0.02, adverso
    assert abs(adverso["van"] - (-16257.55)) <= 0.05, adverso
    assert abs(adverso["tir"] - 0.1295) <= 0.0005, adverso
    assert abs(adverso["cb"] - 0.9936) <= 0.0002, adverso

    assert abs(mitigado["inv_inicial"] - 182089.53) <= 0.02, mitigado
    assert abs(mitigado["van"] - 154203.66) <= 0.05, mitigado
    assert abs(mitigado["tir"] - 0.3464) <= 0.0005, mitigado
    assert abs(mitigado["cb"] - 1.0581) <= 0.0002, mitigado

    return {"base": base, "adverso": adverso, "mitigado": mitigado}


def verificar_alternativa_plan() -> dict:
    """Evaluar deterministicamente la alternativa Base + Plan Preventivo Integrado sin duplicar demanda."""
    ahorro_plant = 1.0 - (18.73 / 700.35)
    mat_plan = BASE_MAT * ahorro_plant
    con_plan_mix_base = eval_kaisen_fce(
        demanda_anual=0.90 * BASE_DEMANDA_ANUAL,
        b2b_anual=np.array([36.0, 48.0, 60.0, 60.0, 60.0]),
        mat_u=mat_plan,
        com_gar_inc=85.50,
        pma_ahorro_u=9.82,
        cf_caja_m=BASE_CF_CAJA_M + 200.00,
        impl_extra=1500.00,
        cok=0.12,
    )
    con_plan_mix_base["ir"] = float(con_plan_mix_base["van"] / con_plan_mix_base["inv_inicial"] + 1.0)

    solo_costos_plan = eval_kaisen_fce(
        demanda_anual=BASE_DEMANDA_ANUAL,
        cf_caja_m=BASE_CF_CAJA_M + 200.00,
        impl_extra=1500.00,
        cok=0.12,
    )
    solo_costos_plan["ir"] = float(solo_costos_plan["van"] / solo_costos_plan["inv_inicial"] + 1.0)

    return {
        "con_plan_mix_base": con_plan_mix_base,
        "solo_costos_plan": solo_costos_plan,
    }


def correr_escenario_mc(u: np.ndarray, *, con_plan: bool, cok: float, sin_b2b: bool = False) -> dict:
    """Correr N iteraciones pareadas (mismas u) para Sin Plan vs Con Plan."""
    n = u.shape[0]
    cap_anual_max = np.full(5, 684.0)  # Capacidad nominal 57 sofas/mes x 12 meses (APF1 y APF2)
    if not con_plan:
        f_dem = _inv_triang(u[:, 0], 0.62, 0.85, 1.05)
        precio_b2c = _inv_triang(u[:, 1], 1620.0, 1760.0, 1850.0)
        f_mat = _inv_triang(u[:, 2], 0.98, 1.08, 1.22)
        f_capex = _inv_triang(u[:, 3], 1.00, 1.10, 1.25)
        marcha_m = _inv_triang(u[:, 4], 1.00, 1.35, 2.00)
        f_ener = _inv_triang(u[:, 5], 1.00, 1.06, 1.16)
        ahorro_plantilla = 1.0
        com_gar_inc = 93.00
        pma_u = 0.0
        impl_extra = 0.0
        monitoreo_m = 0.0
        b2b_base = np.zeros(5, dtype=float)
    else:
        # El plan B2B estabiliza la demanda (3, 4 y 5 u/mes) y protege frente a caidas B2C, respetando el tope fisico de 57 u/mes
        f_dem = _inv_triang(u[:, 0], 0.62, 0.88, 1.02)
        precio_b2c = _inv_triang(u[:, 1], 1690.0, 1785.0, 1850.0)
        f_mat = _inv_triang(u[:, 2], 0.96, 1.06, 1.18)
        f_capex = _inv_triang(u[:, 3], 1.00, 1.03, 1.12)
        marcha_m = _inv_triang(u[:, 4], 1.00, 1.08, 1.30)
        f_ener = _inv_triang(u[:, 5], 1.00, 1.03, 1.10)
        ahorro_plantilla = 1.0 - (18.73 / 700.35)
        com_gar_inc = 50.0 + 17.50 + 18.0  # 85.50
        pma_u = 9.82
        impl_extra = 1500.00  # Plantillas, capacitacion PCC y catalogo B2B (APF3 Tabla 27)
        monitoreo_m = 200.00  # Costo operativo continuo de seguimiento KRI, muestreos PCC y renovacion de convenios
        b2b_base = np.zeros(5, dtype=float) if sin_b2b else np.array([36.0, 48.0, 60.0, 60.0, 60.0])

    vans = np.empty(n, dtype=float)
    inv0s = np.empty(n, dtype=float)
    tirs = np.empty(n, dtype=float)
    cbs = np.empty(n, dtype=float)

    for i in range(n):
        b2c_anual = BASE_DEMANDA_ANUAL * float(f_dem[i])
        b2b_anual = np.minimum(b2b_base, np.maximum(0.0, cap_anual_max - b2c_anual))
        mat_u = BASE_MAT * float(f_mat[i]) * ahorro_plantilla
        elec_u = BASE_ELEC_U * float(f_ener[i])
        cf_caja_m = BASE_CF_CAJA_M + BASE_CF_LUZ_M * (float(f_ener[i]) - 1.0) + monitoreo_m
        res = eval_kaisen_fce(
            demanda_anual=b2c_anual,
            precio_b2c=float(precio_b2c[i]),
            mat_u=mat_u,
            elec_u=elec_u,
            com_gar_inc=com_gar_inc,
            pma_ahorro_u=pma_u,
            cf_caja_m=cf_caja_m,
            mach_mult=float(f_capex[i]),
            perm_mult=float(f_capex[i]),
            marcha_meses=float(marcha_m[i]),
            impl_extra=impl_extra,
            b2b_anual=b2b_anual,
            cok=cok,
        )
        vans[i] = res["van"]
        inv0s[i] = res["inv_inicial"]
        tirs[i] = res["tir"]
        cbs[i] = res["cb"]

    pct_keys = [1, 5, 10, 25, 50, 75, 90, 95, 99]
    van_pcts = {f"P{p}": float(np.percentile(vans, p)) for p in pct_keys}
    inv_pcts = {f"P{p}": float(np.percentile(inv0s, p)) for p in [5, 50, 90, 95]}

    valid_tirs = tirs[~np.isnan(tirs)]
    return {
        "n": n,
        "cok": cok,
        "con_plan": con_plan,
        "van_mean": float(np.mean(vans)),
        "van_std": float(np.std(vans, ddof=1)),
        "van_min": float(np.min(vans)),
        "van_max": float(np.max(vans)),
        "van_percentiles": van_pcts,
        "prob_van_neg": float(np.mean(vans < 0.0) * 100.0),
        "prob_van_pos": float(np.mean(vans >= 0.0) * 100.0),
        "prob_tir_ge_cok": float(np.mean(np.nan_to_num(tirs, nan=-1.0) >= cok) * 100.0),
        "tir_mean": float(np.mean(valid_tirs)) if len(valid_tirs) else float("nan"),
        "tir_p50": float(np.percentile(valid_tirs, 50)) if len(valid_tirs) else float("nan"),
        "cb_mean": float(np.mean(cbs)),
        "inv_mean": float(np.mean(inv0s)),
        "inv_p90": inv_pcts["P90"],
        "inv_percentiles": inv_pcts,
        "arrays": {
            "vans": vans,
            "inv0s": inv0s,
            "inputs": np.column_stack([f_dem, precio_b2c, f_mat, f_capex, marcha_m, f_ener]),
        },
    }


def _spearman_corr(x: np.ndarray, y: np.ndarray) -> float:
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def calcular_tornado_y_muestras(u: np.ndarray, mc_sin: dict, mc_con: dict) -> dict:
    """Calcular analisis Tornado (P5-P95 univariante + Spearman) y 5 muestras auditables."""
    # P5 y P95 de cada variable en Sin Plan (para identificar drivers dominantes)
    specs = [
        ("Demanda comercial B2C", 0, (0.62, 0.85, 1.05)),
        ("Costo de materiales directos", 2, (0.98, 1.08, 1.22)),
        ("Precio unitario promedio", 1, (1620.0, 1760.0, 1850.0)),
        ("Retraso en marcha blanca", 4, (1.00, 1.35, 2.00)),
        ("Sobrecosto CAPEX y permisos", 3, (1.00, 1.10, 1.25)),
        ("Tarifa electrica y energia", 5, (1.00, 1.06, 1.16)),
    ]
    modes = {
        "f_dem": 0.85,
        "precio_b2c": 1760.0,
        "f_mat": 1.08,
        "f_capex": 1.10,
        "marcha_m": 1.35,
        "f_ener": 1.06,
    }
    def _eval_point(d: dict) -> float:
        return eval_kaisen_fce(
            demanda_anual=BASE_DEMANDA_ANUAL * d["f_dem"],
            precio_b2c=d["precio_b2c"],
            mat_u=BASE_MAT * d["f_mat"],
            elec_u=BASE_ELEC_U * d["f_ener"],
            cf_caja_m=BASE_CF_CAJA_M + BASE_CF_LUZ_M * (d["f_ener"] - 1.0),
            mach_mult=d["f_capex"],
            perm_mult=d["f_capex"],
            marcha_meses=d["marcha_m"],
            cok=0.12,
        )["van"]

    van_modal = _eval_point(modes)
    key_map = ["f_dem", "precio_b2c", "f_mat", "f_capex", "marcha_m", "f_ener"]
    inp_sin = mc_sin["arrays"]["inputs"]
    vans_sin = mc_sin["arrays"]["vans"]
    inp_con = mc_con["arrays"]["inputs"]
    vans_con = mc_con["arrays"]["vans"]

    tornado = []
    for label, col_idx, params in specs:
        k = key_map[col_idx]
        p5_x = float(_inv_triang(np.array([0.05]), *params)[0])
        p95_x = float(_inv_triang(np.array([0.95]), *params)[0])
        d_low = dict(modes)
        d_low[k] = p5_x
        d_high = dict(modes)
        d_high[k] = p95_x
        v1 = _eval_point(d_low)
        v2 = _eval_point(d_high)
        v_min, v_max = min(v1, v2), max(v1, v2)
        rho_sin = _spearman_corr(inp_sin[:, col_idx], vans_sin)
        rho_con = _spearman_corr(inp_con[:, col_idx], vans_con)
        tornado.append({
            "variable": label,
            "van_modal": round(van_modal, 2),
            "van_p5_var": round(v1, 2),
            "van_p95_var": round(v2, 2),
            "van_low": round(v_min, 2),
            "van_high": round(v_max, 2),
            "amplitud": round(v_max - v_min, 2),
            "spearman_sin_plan": round(rho_sin, 4),
            "spearman_con_plan": round(rho_con, 4),
        })

    tornado.sort(key=lambda r: r["amplitud"], reverse=True)

    # 5 iteraciones auditables concretas (indices fijos)
    sample_idx = [0, 2499, 4999, 7499, 9999]
    muestras = []
    for idx in sample_idx:
        muestras.append({
            "iteracion": idx + 1,
            "sin_plan": {
                "factor_demanda": round(float(inp_sin[idx, 0]), 4),
                "precio_b2c": round(float(inp_sin[idx, 1]), 2),
                "factor_materiales": round(float(inp_sin[idx, 2]), 4),
                "factor_capex": round(float(inp_sin[idx, 3]), 4),
                "meses_marcha_blanca": round(float(inp_sin[idx, 4]), 3),
                "factor_energia": round(float(inp_sin[idx, 5]), 4),
                "inv_inicial": round(float(mc_sin["arrays"]["inv0s"][idx]), 2),
                "van_12": round(float(vans_sin[idx]), 2),
            },
            "con_plan": {
                "factor_demanda": round(float(inp_con[idx, 0]), 4),
                "precio_b2c": round(float(inp_con[idx, 1]), 2),
                "factor_materiales": round(float(inp_con[idx, 2]), 4),
                "factor_capex": round(float(inp_con[idx, 3]), 4),
                "meses_marcha_blanca": round(float(inp_con[idx, 4]), 3),
                "factor_energia": round(float(inp_con[idx, 5]), 4),
                "inv_inicial": round(float(mc_con["arrays"]["inv0s"][idx]), 2),
                "van_12": round(float(vans_con[idx]), 2),
            },
        })

    return {"van_modal_sin_plan": round(van_modal, 2), "tornado": tornado, "muestras_auditables": muestras}


def _load_fonts():
    font_dir = Path("C:/Windows/Fonts")
    return {
        "title": ImageFont.truetype(str(font_dir / "arialbd.ttf"), 28),
        "subtitle": ImageFont.truetype(str(font_dir / "arial.ttf"), 18),
        "axis_title": ImageFont.truetype(str(font_dir / "arialbd.ttf"), 17),
        "tick": ImageFont.truetype(str(font_dir / "arial.ttf"), 15),
        "legend": ImageFont.truetype(str(font_dir / "arialbd.ttf"), 16),
        "small": ImageFont.truetype(str(font_dir / "arial.ttf"), 14),
    }


def render_distribucion_png(mc_sin_12: dict, mc_con_12: dict) -> None:
    """Renderizar histograma comparativo de densidad y CDF del VAN (COK 12%)."""
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    w, h = 1600, 860
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f = _load_fonts()

    # Paleta institucional KAISEN
    navy = (22, 48, 82)
    red = (186, 49, 49)
    red_fill = (232, 138, 138)
    teal = (15, 118, 110)
    teal_fill = (128, 203, 196)
    slate = (90, 102, 118)
    grid = (229, 234, 240)
    bg_plot = (250, 251, 253)

    # Margenes del grafico
    left, top, right, bottom = 115, 115, 1465, 735
    pw, ph = right - left, bottom - top
    draw.rectangle([left, top, right, bottom], fill=bg_plot, outline=(200, 208, 218), width=2)

    # Titulos
    draw.text((left, 28), "Simulacion Monte Carlo (N = 10,000): Distribucion del VAN Economico (COK = 12 %)", fill=navy, font=f["title"])
    draw.text((left, 68), "Comparacion pareada antes (Sin Plan) y despues (Con Plan de Riesgos Implementado) en miles de soles (S/)", fill=slate, font=f["subtitle"])

    vans_sin = mc_sin_12["arrays"]["vans"] / 1000.0
    vans_con = mc_con_12["arrays"]["vans"] / 1000.0

    xmin, xmax = -550.0, 800.0
    bins = np.linspace(xmin, xmax, 46)
    c_sin, _ = np.histogram(vans_sin, bins=bins)
    c_con, _ = np.histogram(vans_con, bins=bins)
    p_sin = c_sin / len(vans_sin) * 100.0
    p_con = c_con / len(vans_con) * 100.0
    ymax = max(float(np.max(p_sin)), float(np.max(p_con))) * 1.18

    def x_px(val: float) -> float:
        return left + (val - xmin) / (xmax - xmin) * pw

    def y_px(pct: float) -> float:
        return bottom - (pct / ymax) * ph

    def y_cdf_px(prob_0_100: float) -> float:
        return bottom - (prob_0_100 / 100.0) * ph

    # Grilla horizontal (frecuencia %) y eje Y
    for tick_y in [0, 2, 4, 6, 8, 10]:
        if tick_y <= ymax:
            yp = int(round(y_px(tick_y)))
            draw.line([left, yp, right, yp], fill=grid, width=1)
            txt = f"{tick_y} %"
            bbox = draw.textbbox((0, 0), txt, font=f["tick"])
            draw.text((left - 14 - (bbox[2] - bbox[0]), yp - 9), txt, fill=slate, font=f["tick"])

    # Eje Y derecho (CDF 0% - 100%)
    for tick_c in [0, 25, 50, 75, 100]:
        yc = int(round(y_cdf_px(tick_c)))
        txt = f"{tick_c} %"
        draw.text((right + 12, yc - 9), txt, fill=navy, font=f["tick"])

    # Grilla vertical (VAN en miles de S/)
    for tick_x in range(-500, 801, 100):
        xp = int(round(x_px(tick_x)))
        draw.line([xp, top, xp, bottom], fill=grid, width=1)
        txt = f"{tick_x}"
        bbox = draw.textbbox((0, 0), txt, font=f["tick"])
        draw.text((xp - (bbox[2] - bbox[0]) // 2, bottom + 10), txt, fill=slate, font=f["tick"])

    # Histograma Sin Plan (rojo translucido simulado en capa RGBA)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for i in range(len(bins) - 1):
        x0 = int(round(x_px(bins[i]))) + 1
        x1 = int(round(x_px(bins[i + 1]))) - 1
        if p_sin[i] > 0:
            y0 = int(round(y_px(p_sin[i])))
            odraw.rectangle([x0, y0, x1, bottom], fill=(*red_fill, 155), outline=(*red, 210), width=1)
        if p_con[i] > 0:
            y0 = int(round(y_px(p_con[i])))
            odraw.rectangle([x0, y0, x1, bottom], fill=(*teal_fill, 145), outline=(*teal, 220), width=1)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    # Curvas CDF acumuladas
    xs_grid = np.linspace(xmin, xmax, 220)
    sorted_sin = np.sort(vans_sin)
    sorted_con = np.sort(vans_con)
    cdf_sin = np.searchsorted(sorted_sin, xs_grid, side="right") / len(sorted_sin) * 100.0
    cdf_con = np.searchsorted(sorted_con, xs_grid, side="right") / len(sorted_con) * 100.0
    pts_sin = [(x_px(xv), y_cdf_px(yv)) for xv, yv in zip(xs_grid, cdf_sin)]
    pts_con = [(x_px(xv), y_cdf_px(yv)) for xv, yv in zip(xs_grid, cdf_con)]
    draw.line(pts_sin, fill=red, width=4)
    draw.line(pts_con, fill=teal, width=4)

    # Linea de corte VAN = 0
    x_zero = int(round(x_px(0.0)))
    for yy in range(top, bottom, 14):
        draw.line([x_zero, yy, x_zero, min(yy + 8, bottom)], fill=navy, width=3)
    draw.text((x_zero + 8, top + 8), "Umbral VAN = S/ 0", fill=navy, font=f["legend"])

    # Medias verticales
    mean_sin_k = mc_sin_12["van_mean"] / 1000.0
    mean_con_k = mc_con_12["van_mean"] / 1000.0
    xm_sin = int(round(x_px(mean_sin_k)))
    xm_con = int(round(x_px(mean_con_k)))
    draw.line([xm_sin, top + 34, xm_sin, bottom], fill=red, width=2)
    draw.line([xm_con, top + 34, xm_con, bottom], fill=teal, width=2)

    # Cajas de resumen estadistico (esquina superior izquierda y derecha dentro de area limpia)
    box_w, box_h = 370, 126
    draw.rectangle([left + 18, top + 18, left + 18 + box_w, top + 18 + box_h], fill=(255, 248, 248), outline=red, width=2)
    draw.rectangle([left + 18, top + 28, left + 36, top + 44], fill=red_fill, outline=red, width=1)
    draw.text((left + 44, top + 26), "Sin Plan de Riesgos (COK 12 %)", fill=red, font=f["legend"])
    draw.text((left + 28, top + 54), f"Media: S/ {mc_sin_12['van_mean']:,.0f}  |  P50: S/ {mc_sin_12['van_percentiles']['P50']:,.0f}", fill=navy, font=f["small"])
    draw.text((left + 28, top + 78), f"P5: S/ {mc_sin_12['van_percentiles']['P5']:,.0f}  |  P95: S/ {mc_sin_12['van_percentiles']['P95']:,.0f}", fill=navy, font=f["small"])
    draw.text((left + 28, top + 102), f"Prob. viabilidad (VAN >= 0): {mc_sin_12['prob_van_pos']:.2f} %", fill=red, font=f["legend"])

    rx_box = right - box_w - 18
    draw.rectangle([rx_box, top + 18, rx_box + box_w, top + 18 + box_h], fill=(242, 251, 249), outline=teal, width=2)
    draw.rectangle([rx_box + 12, top + 28, rx_box + 30, top + 44], fill=teal_fill, outline=teal, width=1)
    draw.text((rx_box + 38, top + 26), "Con Plan Implementado (COK 12 %)", fill=teal, font=f["legend"])
    draw.text((rx_box + 14, top + 54), f"Media: S/ {mc_con_12['van_mean']:,.0f}  |  P50: S/ {mc_con_12['van_percentiles']['P50']:,.0f}", fill=navy, font=f["small"])
    draw.text((rx_box + 14, top + 78), f"P5: S/ {mc_con_12['van_percentiles']['P5']:,.0f}  |  P95: S/ {mc_con_12['van_percentiles']['P95']:,.0f}", fill=navy, font=f["small"])
    draw.text((rx_box + 14, top + 102), f"Prob. viabilidad (VAN >= 0): {mc_con_12['prob_van_pos']:.2f} %", fill=teal, font=f["legend"])

    # Etiquetas de ejes
    x_label = "Valor Actual Neto Economico - VAN (miles de S/)"
    xb = draw.textbbox((0, 0), x_label, font=f["axis_title"])
    draw.text(((left + right - (xb[2] - xb[0])) // 2, bottom + 46), x_label, fill=navy, font=f["axis_title"])

    draw.text((18, top - 24), "Frecuencia (%)", fill=slate, font=f["axis_title"])
    draw.text((right - 20, top - 24), "Prob. acum. (%)", fill=navy, font=f["axis_title"])
    draw.text((left, h - 38), "Fuente: Simulacion estocastica KAISEN S.A.C. (semilla reproducible 20261209; muestreo pareado con N = 10,000 corridas; curvas solidas = CDF).", fill=slate, font=f["small"])

    img.save(FIG_DIST)


def render_tornado_png(tornado_data: dict) -> None:
    """Renderizar diagrama de Tornado univariante (rango P5-P95) y correlacion Spearman."""
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    w, h = 1600, 780
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f = _load_fonts()

    navy = (22, 48, 82)
    red = (186, 49, 49)
    teal = (15, 118, 110)
    slate = (90, 102, 118)
    grid = (229, 234, 240)
    bg_plot = (250, 251, 253)

    rows = tornado_data["tornado"]
    v_modal = tornado_data["van_modal_sin_plan"] / 1000.0

    left, top, right, bottom = 365, 125, 1495, 650
    pw = right - left
    draw.rectangle([left, top, right, bottom], fill=bg_plot, outline=(200, 208, 218), width=2)

    draw.text((65, 28), "Analisis de Sensibilidad Tornado (Sin Plan, COK = 12 %): Impacto en el VAN (miles de S/)", fill=navy, font=f["title"])
    draw.text((65, 68), f"Oscilacion del VAN entre percentiles P5 y P95 de cada variable alrededor del VAN modal (S/ {v_modal:,.1f} mil) y rho de Spearman", fill=slate, font=f["subtitle"])

    xmin, xmax = -240.0, 400.0

    def x_px(val_k: float) -> float:
        return left + (val_k - xmin) / (xmax - xmin) * pw

    for tick_x in range(-200, 401, 50):
        xp = int(round(x_px(tick_x)))
        draw.line([xp, top, xp, bottom], fill=grid, width=1)
        txt = f"{tick_x}"
        bbox = draw.textbbox((0, 0), txt, font=f["tick"])
        draw.text((xp - (bbox[2] - bbox[0]) // 2, bottom + 10), txt, fill=slate, font=f["tick"])

    x_zero = int(round(x_px(0.0)))
    draw.line([x_zero, top, x_zero, bottom], fill=(160, 168, 180), width=2)
    x_mod = int(round(x_px(v_modal)))
    draw.line([x_mod, top, x_mod, bottom], fill=navy, width=3)
    draw.text((x_mod - 58, top - 24), f"Modal: {v_modal:.1f}", fill=navy, font=f["legend"])

    n_rows = len(rows)
    row_h = (bottom - top) / n_rows
    for i, r in enumerate(rows):
        yc = top + (i + 0.5) * row_h
        bh = 36
        y0, y1 = int(yc - bh / 2), int(yc + bh / 2)
        v_low_k = r["van_low"] / 1000.0
        v_high_k = r["van_high"] / 1000.0
        xl = int(round(x_px(v_low_k)))
        xh = int(round(x_px(v_high_k)))

        # Barra izquierda (impacto a la baja respecto al modal)
        if xl < x_mod:
            draw.rectangle([xl, y0, x_mod, y1], fill=(224, 102, 102), outline=red, width=2)
        # Barra derecha (impacto al alza respecto al modal)
        if xh > x_mod:
            draw.rectangle([x_mod, y0, xh, y1], fill=(77, 166, 158), outline=teal, width=2)

        # Etiqueta de variable a la izquierda
        lbl = f"{r['variable']}"
        lb = draw.textbbox((0, 0), lbl, font=f["legend"])
        draw.text((left - 18 - (lb[2] - lb[0]), yc - 16), lbl, fill=navy, font=f["legend"])
        sub_lbl = f"rho Spearman = {r['spearman_sin_plan']:+.3f}  |  Amplitud: S/ {r['amplitud']/1000.0:,.1f} mil"
        sb = draw.textbbox((0, 0), sub_lbl, font=f["small"])
        draw.text((left - 18 - (sb[2] - sb[0]), yc + 4), sub_lbl, fill=slate, font=f["small"])

        # Valores en los extremos
        t_low = f"{v_low_k:,.1f}"
        t_high = f"{v_high_k:,.1f}"
        tlb = draw.textbbox((0, 0), t_low, font=f["small"])
        draw.text((xl - 8 - (tlb[2] - tlb[0]), yc - 8), t_low, fill=red, font=f["small"])
        draw.text((xh + 8, yc - 8), t_high, fill=teal, font=f["small"])

    # Leyenda inferior derecha (zona libre de barras largas)
    leg_x0, leg_y0, leg_x1, leg_y1 = right - 425, bottom - 96, right - 18, bottom - 18
    draw.rectangle([leg_x0, leg_y0, leg_x1, leg_y1], fill=(255, 255, 255), outline=(200, 208, 218), width=2)
    draw.rectangle([leg_x0 + 15, leg_y0 + 14, leg_x0 + 35, leg_y0 + 32], fill=(224, 102, 102), outline=red, width=1)
    draw.text((leg_x0 + 45, leg_y0 + 14), "Escenario adverso de la variable (P5/P95)", fill=navy, font=f["small"])
    draw.rectangle([leg_x0 + 15, leg_y0 + 42, leg_x0 + 35, leg_y0 + 60], fill=(77, 166, 158), outline=teal, width=1)
    draw.text((leg_x0 + 45, leg_y0 + 42), "Escenario favorable de la variable (P5/P95)", fill=navy, font=f["small"])

    x_label = "Valor Actual Neto Economico - VAN (miles de S/, COK = 12 %)"
    xb = draw.textbbox((0, 0), x_label, font=f["axis_title"])
    draw.text(((left + right - (xb[2] - xb[0])) // 2, bottom + 42), x_label, fill=navy, font=f["axis_title"])
    draw.text((65, h - 42), "Fuente: Calculo de sensibilidad P5-P95 sobre modelo APF3 y correlaciones de rango de Spearman sobre N = 10,000 corridas Sin Plan.", fill=slate, font=f["small"])

    img.save(FIG_TORNADO)


def main() -> None:
    det = verificar_deterministico()
    rng = np.random.default_rng(20261209)
    n = 10000
    u = rng.random((n, 6))

    alt_plan = verificar_alternativa_plan()
    sin_12 = correr_escenario_mc(u, con_plan=False, cok=0.12)
    con_12 = correr_escenario_mc(u, con_plan=True, cok=0.12)
    sin_15 = correr_escenario_mc(u, con_plan=False, cok=0.15)
    con_15 = correr_escenario_mc(u, con_plan=True, cok=0.15)
    con_sin_b2b_12 = correr_escenario_mc(u, con_plan=True, cok=0.12, sin_b2b=True)
    con_sin_b2b_15 = correr_escenario_mc(u, con_plan=True, cok=0.15, sin_b2b=True)

    inv_con = con_12["arrays"]["inv0s"]
    i0_det_mix = alt_plan["con_plan_mix_base"]["inv_inicial"]
    i0_det_cota = alt_plan["solo_costos_plan"]["inv_inicial"]
    cobertura = {
        "referencia_anterior_158298_66": 158298.66,
        "corridas_sobre_158298_66": int(np.sum(inv_con > 158298.66)),
        "corridas_sobre_i0_det_mix": int(np.sum(inv_con > i0_det_mix)),
        "inv_min_con_plan": float(np.min(inv_con)),
        "inv_mean_con_plan": float(np.mean(inv_con)),
        "inv_p90_con_plan": float(np.percentile(inv_con, 90)),
        "inv_max_con_plan": float(np.max(inv_con)),
        "brecha_p90_vs_158298_66": float(np.percentile(inv_con, 90) - 158298.66),
        "brecha_p90_vs_i0_det_mix": float(np.percentile(inv_con, 90) - i0_det_mix),
        "brecha_p90_vs_i0_cota_costos": float(np.percentile(inv_con, 90) - i0_det_cota),
    }

    extra = calcular_tornado_y_muestras(u, sin_12, con_12)
    render_distribucion_png(sin_12, con_12)
    render_tornado_png(extra)

    def _strip(d: dict) -> dict:
        return {k: v for k, v in d.items() if k != "arrays"}

    payload = {
        "seed": 20261209,
        "iteraciones": n,
        "verificacion_apf3": det,
        "alternativa_recomendada_deterministica": alt_plan,
        "cobertura_arranque": cobertura,
        "escenarios": {
            "sin_plan_12": _strip(sin_12),
            "con_plan_12": _strip(con_12),
            "sin_plan_15": _strip(sin_15),
            "con_plan_15": _strip(con_15),
            "con_plan_sin_b2b_12": _strip(con_sin_b2b_12),
            "con_plan_sin_b2b_15": _strip(con_sin_b2b_15),
        },
        "sensibilidad": extra,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print("OK deterministic verification and Monte Carlo N=10000 completed.")
    for k, v in payload["escenarios"].items():
        print(
            f"{k}: mean={v['van_mean']:.2f}, std={v['van_std']:.2f}, "
            f"P5={v['van_percentiles']['P5']:.2f}, P50={v['van_percentiles']['P50']:.2f}, "
            f"P95={v['van_percentiles']['P95']:.2f}, P(VAN>=0)={v['prob_van_pos']:.2f}%, "
            f"INV_mean={v['inv_mean']:.2f}, INV_P90={v['inv_p90']:.2f}"
        )


if __name__ == "__main__":
    main()
