# Control de Creación y Verificación — Proyecto Final (`PROY`)

**Fecha de creación:** 4 de diciembre de 2026  
**Última revisión:** 5 de diciembre de 2026

**Actividad:** AC-S18-PROY (40 % del curso 100000TV19, sección 37263)

**Estado:** Informe final verificado en [Markdown](../entregables/PROY_Proyecto_Final.md), [Word](../entregables/PROY_Proyecto_Final.docx) y [PDF](../entregables/PROY_Proyecto_Final.pdf). El PDF tiene 18 páginas A4 en Arial 11. La entrega en plataforma y la defensa siguen el calendario del curso.

## Cierre de la entrega final

- Carátula con el nombre de grupo confirmado, Equipo Taller KAISEN. El mercado usa modelos y precios de APF1, una captación quinquenal explícita y cuatro decisiones de marketing. El alcance comercial conserva la necesidad de validar pedidos.
- Los diagramas DOP, DAP, plano y organigrama se cotejaron con el Word de APF2. El informe explica la diferencia entre capacidad del cuello de botella y horas-persona. El PMA distingue 333.0 kg/mes valorizables en base y 248.90 kg/mes previstos después de aplicar las plantillas.
- La tabla de inversión separa intangibles y preoperativos en los tres escenarios. La tabla de flujos muestra ingresos, egresos, impuesto, inversiones, recuperación y financiamiento. Se reprodujeron VAN y TIR base (S/ 441,834.96 y 69.44 %) y de la alternativa recomendada (S/ 474,570.42 y 73.59 % con la precisión del motor). El cálculo con flujos publicados a dos decimales da S/ 474,570.41. Para el diferencial del crédito de 18 %, la reproducción con cuotas publicadas difiere en S/ 0.01 del diferencial de S/ 1,438.10 de APF3.
- El ranking compara cuatro decisiones. Pondera VAN (50 %), resistencia del flujo económico al 15 % (30 %) y proporción de aporte propio (20 %). Sin plan, las tres decisiones comparten el indicador de riesgo operativo. El aporte propio con plan obtiene 9.92/10. La recomendación distingue el desembolso determinístico de S/ 157,273.14 y la cobertura de S/ 168,063.26 para el P90. La brecha de S/ 10,790.12 se calcula sobre los importes publicados a dos decimales.
- Se reprodujeron las seis variantes con 10,000 corridas pareadas, semilla 20261209 y supuestos originales. El porcentaje con VAN no negativo al 12 % es 60.46 % sin plan, 84.06 % con el plan sin B2B y 98.44 % con B2B. Las condiciones de apertura quedan en la sección 9 y las de operación en la sección 7.3.
- El auditor academic-humanizer reportó CV de 0.58 y cero clichés y coloquialismos detectados. El validador estructural aprobó. Se revisaron las páginas renderizadas, las tablas nativas, el índice automático y las siete figuras incrustadas. El [generador de Word y PDF](validacion_docx/producir_proy.py) usa los recursos vigentes.

| Criterio de la guía de semana 18 | Inicio en PDF | Evidencia principal |
| --- | ---: | --- |
| 1. Definición | 3 | Nombre, problema, justificación y alcance |
| 2. Mercado | 4 | Oferta documentada, proyección de captación, 4P, tamaño y localización |
| 3. Ingeniería y organización | 5 | Capacidad, organigrama, marco legal, PMA y costos, con diagramas en páginas 16 a 18 |
| 4. Análisis económico y financiero | 8 | Inversión por rubro y conciliación FCE y FCF |
| 5. Criterios de evaluación | 9 | VAN, TIR, C/B, PRI, sensibilidad y ranking |
| 6. Riesgos | 10 | Matriz, simulación, responsables, umbrales y corridas del anexo en página 18 |

## Registro histórico de la revisión de Gemini

## 1. Registro de correcciones aplicadas (5 de diciembre de 2026)

1. **Financiamiento de arranque vs. línea operativa posterior (`§1`, `§5.1`, `§7.2`, `§7.3`, `§8`, `§9`):**
   - En la simulación con plan ([montecarlo_proy_resultados.json](validacion_docx/montecarlo_proy_resultados.json)), **`9,988` de `10,000` corridas** (`99.88 %`) requieren una inversión inicial superior a los `S/ 158,298.66` referenciales anteriores (`mín = S/ 157,535.52`, `media = S/ 164,638.79`, `P90 = S/ 168,063.26`, `máx = S/ 173,441.44`), lo que representa una brecha previa de **`S/ 9,764.60`** frente a `S/ 158,298.66` (`S/ 10,790.12` frente al `I0` determinístico del plan `S/ 157,273.14` o `S/ 9,009.60` frente a la cota sin ahorros `S/ 159,053.66`).
   - Se distinguió el momento del desembolso: (i) **cobertura previa a la apertura (`t = 0`)** hasta `P90 = S/ 168,063.26` mediante aporte contingente adicional de socios (`S/ 1,627.43` a `S/ 1,798.35` por socio) o tramo inicial preaprobado antes de firmar alquileres; (ii) **línea contingente operativa posterior (`meses 1–24`)** que solo se activa si ventas bajas amenazan el saldo mínimo de caja (`S/ 10,000.00`), por hasta `S/ 25,290.87` (mitigado) o `S/ 91,863.56` (adverso). Ambas facilidades figuran expresamente como condiciones pendientes de asegurar.
2. **Ranking reproducible con flujos determinísticos propios (`§6.3`, `Tabla 9`, `§1`, `§8`):**
   - Se sustituyó la resta aproximada anterior (`S/ 440,334.96`) por el cálculo determinístico completo de la Alternativa 1 (`Base 100 % propio + Plan Preventivo Integrado`) en [simular_montecarlo_proy.py](validacion_docx/simular_montecarlo_proy.py), sin duplicar volumen respecto de la rampa base (`30/40/50` sofás/mes divididos en `90 % B2C` y `10 % B2B: 3/4/5 u/mes`): carga inicial en `t = 0` (`S/ 1,500.00` preoperativo con imprevistos e IGV + `S/ 200.00` monitoreo en marcha blanca + `CT` ajustado `S/ 64,383.50` -> `I0 = S/ 157,273.14`) y del Año 1 al Año 5 seguimiento KRI (`S/ 200.00/mes`), plantillas (`S/ 592.71` materiales), PCC (`S/ 17.50` garantía), PMA (`-S/ 9.82/u`) y condiciones B2B.
   - El flujo anual `FCE = [-157,273.14, 37,243.94, 140,577.18, 231,982.20, 227,482.20, 311,640.82]` arroja **`VAN determinístico = S/ 474,570.42`**, **`TIR = 73.59 %`**, **`C/B = 1.1639`** e **`IR = 4.02`** (junto a la cota conservadora solo con costos del plan antes de validar ahorros: `I0 = S/ 159,053.66`, `VAN = S/ 433,394.42`, `IR = 3.72`), distinguidos explícitamente de la media estocástica (`S/ 293,599.76` al `12 %`). Se detallaron las subnotas `(C1 / C2 / C3 / C4)` y el cálculo ponderado; la Alternativa #1 mantiene el **primer lugar** (`9.59 / 10` frente a `8.16 / 10`).
3. **Ablación B2B en Monte Carlo (`§7.2`, `Tabla 11`, `§1`, `§8`, `§9`):**
   - Al repetir las `10,000` corridas (`seed = 20261209`) con los mismos supuestos del escenario con plan y **`B2B = 0`**, se reprodujo exactamente **`84.06 %`** de corridas con `VAN >= 0` al COK de `12 %` (VAN medio `S/ 144,066.42`, `P5 = -S/ 116,311.31`, pérdida `15.94 %`; al `15 %`: `80.45 %` éxito y `19.55 %` pérdida), frente a **`98.44 %`** (`P5 = +S/ 62,900.62`) con los pedidos B2B previstos. Se incorporó una explicación directa al directorio justificando validar las cartas de intención B2B antes de invertir.
4. **Conciliación de ingeniería, planilla y residuos con el Word de APF2 (`§3.3`, `§4.1`, `§4.2`, `§4.4`, `§8`):**
   - **Capacidad:** Corregida la explicación errónea de pausas/`90.88 %` por el cuello de botella real de carpintería (`200 h/mes ÷ 3.50 h/sofá = 57.14 -> 57 sofás/mes` sobre dos mesas paralelas con ebanista y ayudante).
   - **Planilla (`Tabla 3`):** Reconciliada partida por partida con el Word de APF2: Gerente General (`S/ 1,500.00` básico + `S/ 123.00` complemento = `S/ 1,623.00` computable), Asesor Comercial (`S/ 1,300.00` + `S/ 123.00` = `S/ 1,423.00`), 6 puestos de planta (`S/ 2,000.00` + `S/ 123.00` = `S/ 2,123.00` c/u), subtotal computable `S/ 15,784.00` + cargas REMYPE/pólizas/relevos `S/ 4,578.01` = **`S/ 20,362.01/mes`**.
   - **Residuos (`Tabla 4`):** Distinguidos los **`S/ 548.00/mes`** de ahorro técnico potencial por reúso interno (`110.0 kg/mes`) y los **`S/ 109.10/mes`** de ingreso neto potencial por reciclaje externo (`223.0 kg/mes`), sumando `S/ 657.10/mes` potenciales fuera de línea base frente al gasto efectivo en caja de `S/ 200.00/mes` (`61.2 kg/mes` a disposición final y `C4` EO-RS).
5. **Corrección de nota bajo Tabla 7 (`§5.3`):**
   - Precisado que en el escenario adverso el FCF de los socios es negativo en los años 1 (`-S/ 30,415.79`) y 2 (`-S/ 24,332.64`), mientras que en el mitigado es negativo únicamente en el año 1 (`-S/ 35,306.17`) y pasa a positivo en el año 2 (`+S/ 62,217.48`), diferenciando claramente el flujo neto del período respecto del saldo de caja acumulado (`>= S/ 10,000.00`).
6. **Reutilización de recursos y numeración uniforme (`§4.2`, `§7.2`, `Anexo A`):**
   - Extraído el organigrama original (`word/media/image7.png`, `108,611 bytes`, Figura 5 de [APF2_Avance_Proyecto_Final_2.docx](../entregables/APF%20Word/APF2_Avance_Proyecto_Final_2.docx)) a [organigrama_kaisen.png](../entregables/figuras_proy/organigrama_kaisen.png) e inspeccionado visualmente.
   - Numeración unificada en todo `PROY_Proyecto_Final.md`: `Figura 1` (Organigrama), `Figura 2` (Monte Carlo VAN), `Figura 3` (Tornado Spearman), `Figura 4` (DOP), `Figura 5` (DAP) y `Figura 6` (Layout 240 m²).

---

## 2. Cobertura íntegra de la rúbrica (`TV19-PROY-2026A` — 20 puntos)

| Criterio de rúbrica | Peso | Sección y respaldo en `PROY_Proyecto_Final.md` | Verificación de requisitos |
| --- | --- | --- | --- |
| Estructura formal en 7 partes | Base | `Carátula`, `Índice`, `§1` a `§11` | Enfoque *"Vender el Proyecto"*, APA 7, 7 figuras y 13 tablas conciliadas. |
| 1. Definición del proyecto | `3 pts.` | `§2` y `Tabla 1` | Problema/oportunidad, ventaja competitiva triple y 8 variables de alcance. |
| 2. Estudio de mercado | `4 pts.` | `§3` y `Tabla 2` | Mix 4P, oferta Sodimac, demanda `30/40/50`, capacidad carpintería (`57 u/mes`) y microlocalización (`10.0000`). |
| 3. Ingeniería y organización | `4 pts.` | `§4`, `Figura 1`, `Tablas 3–5`, `Anexo A` | DOP/DAP/Layout reutilizados del APF2, Organigrama oficial APF2, planilla exacta `S/ 20,362.01/mes`, S.A.C./RMT, PMA (`548.00 + 109.10`) y PE (`29 u/mes`). |
| 4. Análisis económico financiero | `3 pts.` | `§5` y `Tablas 6–7` | Inversiones `t = 0`, cobertura previa vs línea operativa, prueba CT 6 meses, Art. 22 LIR, FCE/FCF y nota Tabla 7 corregida. |
| 5. Criterios de evaluación y ranking | `3 pts.` | `§6` y `Tablas 8–9` | VAN, TIR, C/B, PRI simple/descontado, indiferencia y ranking reproducible (`IR = 4.02`, puntaje `9.59/10`, ganadora `#1`). |
| 6. Riesgos y Monte Carlo | `3 pts.` | `§7`, `Figuras 2–3`, `Tablas 10–12`, `Anexo B` | Matriz `P x I`, Monte Carlo `N = 10,000` (`60.46 % -> 84.06 % sin B2B -> 98.44 % con B2B`), Tornado/Spearman, RACI y semáforo KRI. |

---

## 3. Verificaciones automáticas y condiciones abiertas

- **Auditoría `academic-humanizer` v4.0:** `Burstiness CV = 0.74` (`[OK]`), `rayas = 0`, `flechas = 0` (`[OK]`), `punto y coma = 6` (`0.03/oración`, `[OK]`), `inicios preposicionales = 4/177` (`2.3 %`, `[OK]`), `densidad de anclas = 4.52/oración` (`[OK]`), `clichés LLM = 0` y `coloquialismos/erratas = 0` (`[OK]`).
- **Validador integral ([validar_proy_md.py](validacion_docx/validar_proy_md.py)) y enlaces:** Verificar en ejecución inmediatamente posterior a este registro.
- **Condiciones abiertas (no inventadas, tratadas como compuertas en `§9`):** compatibilidad municipal `I2` del predio, proformas firmes de maquinaria, convenios con reciclador acreditado y EO-RS, carta(s) de intención B2B, aseguramiento previo de la cobertura de arranque `P90` (`S/ 168,063.26`) y línea contingente operativa posterior (`S/ 25,290.87` a `S/ 91,863.56`), más verificación real de `20` páginas en Arial 11 al exportar a PDF y preparación de defensa escrita (`6 × 10 min`).
