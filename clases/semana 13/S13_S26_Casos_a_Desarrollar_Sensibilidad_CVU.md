# Semana 13 – Sesión 26: Casos Prácticos a Desarrollar (Análisis de Sensibilidad por Shock de $CVU$ + Mitigación)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S13 S26 Repaso práctico del tema revisado en clase` (5–10 nov. 2026)  
> **Archivo fuente:** `S13_S26 Casos a desarrollar.pdf` (`12` páginas – 6 casos grupales)  
> **Eje de análisis:** Análisis determinístico de sensibilidad ante shock severo en costo variable unitario ($CVU$) o tarifa crítica, acompañado de un plan técnico-comercial de mitigación (reducción operativa de costos + ajuste de precio o nuevo ingreso).

---

## 1. Arquitectura de Mitigación ante Shocks de Costo

```mermaid
flowchart LR
    B["Escenario Base<br/>CVU_0, PV_0"] --> S["Shock de Mercado / Insumo<br/>Subida abrupta de CVU"]
    S --> D["Deterioro del Flujo Financiero"]
    D --> M1["Palanca 1: Eficiencia / Ingeniería<br/>(PMA, serverless, rPET, hidrogel, merma)"]
    D --> M2["Palanca 2: Ajuste Comercial / Alianza<br/>(+ΔPV aceptable o nuevo ingreso RSU)"]
    M1 & M2 --> R["Recuperación parcial o total del margen"]
```

---

## 2. Matriz Cuantitativa de Sensibilidad y Mitigación (6 Casos)

| Proyecto | Escenario Base | Shock de $CVU$ / Tarifa | Plan de Mitigación Propuesto | Impacto Neto Unitario Tras Mitigar |
|---|---|---|---|---|
| **1. Los Carnívoros** | $CVU = \text{S/ } 19.46/\text{kg}$ | Sube a **$\text{S/ } 20.46/\text{kg}$** ($+\text{S/ } 1.00/\text{kg}$) | **PMA / eficiencia operativa:** $-\text{S/ } 0.35$ y $-\text{S/ } 0.25$ en $CVU$ ($-\text{S/ } 0.60$) + ajuste comercial **$+\text{S/ } 0.40$** en $PV$ | $CVU_{\text{mit}} = \text{S/ } 19.86/\text{kg}$; $PV$ sube $+\text{S/ } 0.40 \Rightarrow$ recupera exactamente el **$\text{S/ } 1.00/\text{kg}$** ($0.60 + 0.40$) |
| **2. KAISEN** | $CVU = \text{S/ } 500/\text{sofá}$ | Sube a **$\text{S/ } 580/\text{sofá}$** ($+\text{S/ } 80/\text{u}$) | **Optimización de corte y compra:** $-\text{S/ } 30$ y $-\text{S/ } 10$ en $CVU$ ($-\text{S/ } 40$) + incremento **$+\text{S/ } 40$** en $PV$ | $CVU_{\text{mit}} = \text{S/ } 540$; $PV$ sube $+\text{S/ } 40 \Rightarrow$ absorbe íntegro el shock de **$\text{S/ } 80/\text{sofá}$** |
| **3. AgroTrace** | $102\text{ prod/mes}$, $CVU = \text{S/ } 70$ | Sube a **$\text{S/ } 130/\text{prod}$** ($+\text{S/ } 60/\text{prod}$) | **Arquitectura *serverless*:** ahorro de **$-\text{S/ } 40$** en $CVU$ + ajuste de tarifa **$+\text{S/ } 20$** en $PV$ | $CVU_{\text{mit}} = \text{S/ } 90$; $PV$ sube $+\text{S/ } 20 \Rightarrow$ neutraliza **$100\%$** del shock de **$\text{S/ } 60/\text{prod}$** |
| **4. PROYECTADOS** | $6{,}000\text{ t/año}$, $CVU = \text{S/ } 560/\text{t}$ | Sube a **$\text{S/ } 810/\text{t}$** ($+\text{S/ } 250/\text{t}$) | **Optimización térmica/proceso:** **$-\text{S/ } 110/\text{t}$** en $CVU$ + ajuste contractual **$+\text{S/ } 140/\text{t}$** en $PV$ | $CVU_{\text{mit}} = \text{S/ } 700/\text{t}$; $PV$ sube $+\text{S/ } 140/\text{t} \Rightarrow$ compensa exactamente **$\text{S/ } 250/\text{t}$** ($110 + 140$) |
| **5. SIGMA** | $1{,}865.29\text{ m}^2$; agua $35.10\text{ m}^3/\text{mes}$ a $\text{S/ } 10/\text{m}^3$ ($\text{S/ } 351/\text{mes}$) | Tarifa agua se duplica: $\text{S/ } 10 \rightarrow \mathbf{\text{S/ } 20/\text{m}^3}$ sobre $35.10\text{ m}^3/\text{mes}$ ($\text{S/ } 702/\text{mes}$, $+\text{S/ } 351/\text{mes}$) | **Hidrogel agrícola:** reduce consumo de agua en **$-30\%$** ($35.10 \rightarrow 24.57\text{ m}^3/\text{mes}$, gasto $\text{S/ } 491.40/\text{mes}$, ahorro $\text{S/ } 210.60$) + aporte adicional RSU **$+\text{S/ } 200/\text{mes}$** | Alivio total $= \text{S/ } 210.60 + \text{S/ } 200 = \mathbf{+\text{S/ } 410.60/\text{mes}}$, superando el sobrecosto de $+\text{S/ } 351/\text{mes}$ (**superávit neto $+\text{S/ } 59.60/\text{mes}$**) |
| **6. Frutiva Perú** | $60{,}000\text{ bot/mes}$, $CVU = \text{S/ } 3.37/\text{bot}$ | Sube a **$\text{S/ } 5.00/\text{bot}$** ($+\text{S/ } 1.63/\text{bot}$) | **Botellas recicladas rPET:** ahorro de **$-\text{S/ } 0.83/\text{bot}$** + incremento **$+\text{S/ } 0.80/\text{bot}$** en $PV$ | $CVU_{\text{mit}} = \text{S/ } 4.17/\text{bot}$; $PV$ sube $+\text{S/ } 0.80 \Rightarrow$ cierra exactamente la brecha de **$\text{S/ } 1.63/\text{bot}$** ($0.83 + 0.80$) |

---

## 3. Gráfico Comparativo de Shocks vs. Ahorros y Traslado a Precio

```mermaid
xychart-beta
    title "Descomposición de Mitigación por Caso (% del Shock Cubierto)"
    x-axis ["Carnívoros", "KAISEN", "AgroTrace", "PROYECTADOS", "Frutiva"]
    y-axis "Porcentaje (%)" 0 --> 110
    bar [60, 50, 66.7, 44, 50.9]
    line [40, 50, 33.3, 56, 49.1]
```

> *(Barras = porcentaje del shock absorbido internamente mediante eficiencia técnica en $CVU$; línea = porcentaje remanente trasladado al mercado vía precio de venta).*

---

## 4. Claves Metodológicas para Evaluar Sensibilidad en el Proyecto Final

1. **Nunca trasladar $100\%$ del sobrecosto al cliente sin validar elasticidad:** En todos los casos el plan combina mejora interna de ingeniería/procesos ($44\%$ a $67\%$ del shock) con ajuste moderado de precio.
2. **Calcular el efecto sobre el flujo financiado completo:** En negocios de alta rotación como **Frutiva Perú** ($60{,}000\text{ bot/mes}$) o **PROYECTADOS** ($6{,}000\text{ t/año}$), un shock sin mitigar de $\text{S/ } 1.63/\text{bot}$ o $\text{S/ } 250/\text{t}$ representa $-\text{S/ } 97{,}800/\text{mes}$ y $-\text{S/ } 1{,}500{,}000/\text{año}$ respectivamente, destruyendo por completo el VAN del proyecto si no se ejecutan medidas operativas tempranas.
