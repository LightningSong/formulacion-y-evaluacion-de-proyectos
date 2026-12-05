# Control de Creación y Verificación — Proyecto Final (`PROY`)

**Fecha de creación:** 4 de diciembre de 2026  
**Documento auditado:** [PROY_Proyecto_Final.md](../entregables/PROY_Proyecto_Final.md)  
**Actividad y plazo UTP+class:** `AC-S18-PROY` (`40 %` del curso `100000TV19` – Sección `37263`), cierre el **miércoles 9 de diciembre de 2026 a las 13:00 p.m.**  
**Estado de entrega:** Markdown verificado y listo para revisión del equipo y posterior conversión a Word y PDF (`<= 20` páginas en Arial 11) tras la orden explícita *«mandar los cambios a producción»*.

---

## 1. Cobertura íntegra de la rúbrica (`TV19-PROY-2026A` — 20 puntos)

| Criterio de rúbrica | Peso | Sección y respaldo en `PROY_Proyecto_Final.md` | Preguntas guía y elementos obligatorios cubiertos |
| --- | --- | --- | --- |
| Estructura formal en 7 partes | Requisito base | `Carátula`, `Índice`, `§1` a `§11` | Formato gerencial *"Vender el Proyecto"*, enfoque a directorio, APA 7 y anexos visuales (`18.81` págs. estimadas en Arial 11). |
| 1. Definición del proyecto | `3 pts.` | `§2` y `Tabla 1` | a) Problema/oportunidad con precios Sodimac, b) justificación de ventaja triple (bajo pedido, Villa El Salvador, REMYPE/B2B), c) 8 variables de alcance y límites. |
| 2. Estudio de mercado | `4 pts.` | `§3` y `Tabla 2` | a) Mix 4P (`S/ 600/mes` pauta + `S/ 1,800` preop + showroom), b) oferta y rampa quinquenal (`30/40/50` + B2B mitigado), c) capacidad `62.72`/`57 u/mes` y microlocalización ponderada (`10.0000` vs `8.7963`/`8.4821`). |
| 3. Ingeniería y organización | `4 pts.` | `§4`, `Tablas 3–5` y `Anexo A` | a) DOP (`1,122 min`), DAP (`1,178 min`, `1,148 min-persona`, `18 m`, `RC 925 min`) y Layout en U (`240 m²`), b) dotación de 8 personas REMYPE (`S/ 20,362.01/mes`), c) S.A.C./RMT (`S/ 3,355.20` preop, `S/ 209.10/mes`), d) PMA (`394.2 kg/mes`, Leopold, NTP 900.058, `S/ 657.10/mes` valorizables), e) `CVU S/ 712.43`, `CF S/ 30,531.05`, equilibrio `29 u/mes`. |
| 4. Análisis económico financiero | `3 pts.` | `§5` y `Tablas 6–7` | a) Inversión `t = 0` (`S/ 156,798.66` base vs `182,162.22` adverso y `182,089.53` mitigado) y capital de trabajo `S/ 65,863.85` con prueba de 6 meses, b) ingresos, Art. 22 LIR (`+S/ 224.58`), RMT y liquidación (`S/ 81,138.97`), c) FCE y FCF consolidados (base, mixto, adverso y mitigado). |
| 5. Criterios de evaluación y ranking | `3 pts.` | `§6` y `Tablas 8–9` | VAN (`S/ 441,834.96` base; `-16,257.55` adverso; `154,203.66` mitigado), TIR (`69.44 %`; `12.95 %`; `34.64 %`), C/B (`1.1500`; `0.9936`; `1.0581`), PRI (`1.96` y `2.16` años en base), indiferencia (`30.60` y `34.46 u/mes`) y Ranking (`IR` + matriz ponderada `9.35/10`). |
| 6. Riesgos y Monte Carlo | `3 pts.` | `§7`, `Tablas 10–12`, `Anexo B`, `Figuras 1–2 MC` | a) Matriz ISO 31000 / PMBOK (`P x I` de `R1` a `R6`), b) Monte Carlo `N = 10,000` pareado (`COK 12 %` y `15 %`, Tornado y Spearman), c) implementación táctica (Plan Preventivo, Contingencia, Emergencia, RACI y semáforo KRI). |

---

## 2. Trazabilidad cuantitativa y reproducibilidad

- **Motor financiero determinístico:** Verificado en [simular_montecarlo_proy.py](validacion_docx/simular_montecarlo_proy.py) contra las cifras oficiales de [APF3_Avance_Proyecto_Final_3.docx](../entregables/APF%20Word/APF3_Avance_Proyecto_Final_3.docx) y [APF3_Avance_Proyecto_Final_3.md](../entregables/APF3_Avance_Proyecto_Final_3.md), reproduciendo exactamente `I0` (`156,798.66`, `182,162.22`, `182,089.53`), `VAN` (`441,834.96`, `-16,257.55`, `154,203.66`), `TIR` (`69.44 %`, `12.95 %`, `34.64 %`) y `C/B` (`1.1500`, `0.9936`, `1.0581`).
- **Simulación estocástica de Monte Carlo (`seed = 20261209`, `N = 10,000` corridas pareadas):** Resultados exportados en [montecarlo_proy_resultados.json](validacion_docx/montecarlo_proy_resultados.json) y graficados en [montecarlo_van_distribucion.png](../entregables/figuras_proy/montecarlo_van_distribucion.png) y [montecarlo_tornado_sensibilidad.png](../entregables/figuras_proy/montecarlo_tornado_sensibilidad.png), ambos inspeccionados visualmente sin solapamientos ni recortes:
  - `COK 12 % Sin Plan`: VAN medio `S/ 32,161.38`, `P5 = -S/ 240,426.55`, `P50 = S/ 45,023.48`, `P95 = S/ 279,720.61`, `P(VAN >= 0) = 60.46 %`, inversión `P90 = S/ 186,279.01`.
  - `COK 12 % Con Plan`: VAN medio `S/ 293,599.76`, `P5 = S/ 62,900.62`, `P50 = S/ 302,537.66`, `P95 = S/ 503,725.08`, `P(VAN >= 0) = 98.44 %`, inversión `P90 = S/ 168,063.26`.
  - `COK 15 % Sin Plan` vs `Con Plan`: VAN medio `S/ 6,960.57` (`54.75 %` viabilidad) frente a `S/ 250,500.93` (`97.47 %` viabilidad).
  - `Tornado y Spearman`: Demanda B2C (`rho = +0.871`, amplitud `S/ 461.7 mil`), precio (`+0.386`, `S/ 205.1 mil`) y materiales (`-0.250`, `S/ 124.9 mil`) lideran la sensibilidad.

---

## 3. Auditoría de estilo (`academic-humanizer`) y validación técnica

- **Auditoría estilométrica ([audit_humanizer.py](../.agents/skills/academic-humanizer/scripts/audit_humanizer.py)):**
  - `Burstiness CV`: `0.72` (`[OK]`, meta `>= 0.55`)
  - `Higiene ASCII`: `rayas = 0`, `flechas = 0` (`[OK]`)
  - `Punto y coma (;)`: `1` (`0.01/oración`, `[OK]`)
  - `Inicios preposicionales`: `1/164` (`0.6 %`, `[OK]`, meta `<= 15 %`)
  - `Pasiva refleja ('se + verbo')`: `10` (`0.06/oración`)
  - `Densidad de anclas factuales`: `3.51/oración` (`[OK]`, meta `>= 1.20`)
  - `Clichés sintéticos LLM` y `Coloquialismos / erratas`: `0` (`[OK]`)
- **Validación estructural y numérica ([validar_proy_md.py](validacion_docx/validar_proy_md.py)):**
  - `5,091` palabras fuera de tablas y títulos, `13` tablas (`101` filas de datos), `6` imágenes verificadas en disco, `0` anclas rotas, `18.81` páginas estimadas en Word/PDF Arial 11 (`<= 20.00`).

---

## 4. Limitaciones y compuertas vigentes antes de producción `.docx`/`.pdf`

- El documento conserva la honestidad epistémica de [PENDIENTES_VIGENTES.md](PENDIENTES_VIGENTES.md): no se inventaron proformas reales, encuestas muestrales cerradas, certificados municipales `I2` ni convenios recicladores; tales brechas se formalizan como tres compuertas previas de aprobación en `§9` y riesgos monitoreados en `§7`.
- Resta ejecutar el paso final de conversión a `.docx` y `.pdf` en formato institucional (máximo `20` páginas reales verificadas con LibreOffice/Word en Arial 11) únicamente cuando el usuario autorice *«mandar los cambios a producción»*, además de repasar en equipo las seis rondas escritas de defensa (`6 × 10 min`, sin apuntes ni IA).
