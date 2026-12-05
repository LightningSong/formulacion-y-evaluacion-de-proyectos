# Semana 12 – Sesión 24: Casos Prácticos a Desarrollar (Ilusión de Ventas Brutas vs. Flujo Neto Real)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S12 S24 Repaso práctico del tema revisado en clase` (29 oct. – 2 nov. 2026)  
> **Archivo fuente:** `S12_S24 Casos a desarrollar.pdf` (`12` páginas – 6 casos grupales)  
> **Concepto central:** Distinguir la **facturación bruta teórica** del **flujo neto real efectivamente cobrado** tras descontar rebajas comerciales, mermas/devoluciones, incobrables y aumentos de costos fijos y variables.

---

## 1. Cascada de Erosión del Ingreso Bruto al Flujo Real

```mermaid
flowchart TB
    B["Facturación Bruta Teórica<br/>(Q_total × PV_lista)"] --> D1["(-) Descuentos comerciales<br/>y bonificaciones"]
    D1 --> D2["(-) Mermas, rechazos,<br/>devoluciones e incobrables"]
    D2 --> N["(=) Ingreso Neto Efectivamente Cobrado"]
    N --> C["(-) Costo Variable Total<br/>(sobre TODAS las unidades producidas,<br/>incluyendo mermas y rechazos)"]
    C --> F["(-) Costos Fijos Efectivos"]
    F --> R["(=) Flujo Operativo Real"]
```

---

## 2. Resumen Cuantitativo de los 6 Casos

| Proyecto | Parámetros Nominales / Teóricos | Ajustes Comerciales y de Costo Aplicados | Resultado Real vs. Ilusión Bruta |
|---|---|---|---|
| **1. Los Carnívoros** | $Q = 2{,}592\text{ t/año} = 2{,}592{,}000\text{ kg}$ | $3\%$ descuento en $50\%$ del volumen; **$2\%$ merma ($51{,}840\text{ kg}$ a cobro $\text{S/ } 0$)**; CF sube de $\text{S/ } 2{,}702{,}743$ a **$\text{S/ } 3{,}100{,}000$** | Se paga $CVU$ por el $100\%$ procesado mientras solo se cobra el $98\%$ del peso, agravado por descuento y $+\text{S/ } 397{,}257$ de CF |
| **2. KAISEN** | $50\text{ sofás/mes} \times \text{S/ } 700 = \text{S/ } 35{,}000$ brutos | $10\%$ descuento en $25\text{ u}$ ($\text{S/ } 630/\text{u}$); **$2\text{ u}$ rechazadas** (cobro $\text{S/ } 0$, $23\text{ u}$ a $\text{S/ } 700$); CF sube de $\text{S/ } 7{,}400$ a **$\text{S/ } 8{,}600$** | Ingreso real $= 25(630) + 23(700) = 15{,}750 + 16{,}100 = \mathbf{\text{S/ } 31{,}850}$; menos CV ($50 \times 500 = 25{,}000$) menos CF ($\text{S/ } 8{,}600$) $\Rightarrow$ **$-\text{S/ } 1{,}750/\text{mes}$** |
| **3. AgroTrace** | $120\text{ productores}$ totales ($PV = \text{S/ } 350$) | **$30$ con $-15\%$ desc.** ($\text{S/ } 297.50$), **$12$ morosos ($\text{S/ } 0$)**, **$78$ a $\text{S/ } 350$**; $CVU$ sube $\text{S/ } 70 \rightarrow \mathbf{85}$; CF $+\text{S/ } 1{,}500$ ($\text{S/ } 23{,}170 \rightarrow \mathbf{24{,}670}$) | Ingreso real $= 30(297.50) + 78(350) = 8{,}925 + 27{,}300 = \mathbf{\text{S/ } 36{,}225}$ (vs $\text{S/ } 42{,}000$ nominal); CV $= 120 \times 85 = \text{S/ } 10{,}200$; CF efec. $\text{S/ } 24{,}670 \Rightarrow$ sobra $\text{S/ } 1{,}355$ antes de cuota BCP ($\text{S/ } 4{,}256.92$) $\Rightarrow$ **déficit $-\text{S/ } 2{,}901.92/\text{mes}$** |
| **4. PROYECTADOS** | $6{,}000\text{ t/año}$, $PV = \text{S/ } 1{,}341/\text{t}$ | Descuento comercial **$-6\%$** ($\text{S/ } 1{,}341 \rightarrow \mathbf{\text{S/ } 1{,}260.54/\text{t}}$); $CVU$ sube $\text{S/ } 560 \rightarrow \mathbf{\text{S/ } 600/\text{t}}$ | Eroga $+\text{S/ } 240{,}000$ en CV y pierde $\text{S/ } 482{,}760$ en ingresos netos; frente al servicio de deuda y CF completos genera un **déficit financiero reportado de $-\text{S/ } 2{,}075{,}423$** |
| **5. SIGMA** | OPEX base semestral $\text{S/ } 4{,}026$; consumo $210.60\text{ m}^3$ | Consumo sube a **$294.84\text{ m}^3$**; tarifa sube de $\text{S/ } 10 \rightarrow \mathbf{\text{S/ } 12.50/\text{m}^3}$; aporte/ingreso cae de $\text{S/ } 4{,}026$ a **$\text{S/ } 3{,}500$** | Solo el gasto en agua alcanza $294.84 \times 12.50 = \mathbf{\text{S/ } 3{,}685.50}$, superando por sí solo el aporte total de $\text{S/ } 3{,}500$ |
| **6. Frutiva Perú** | $60{,}000\text{ bot} \times \text{S/ } 6 = \text{S/ } 360{,}000$ nominales | **$30{,}000\text{ bot}$ con $-8\%$** ($\text{S/ } 5.52$); **$5\%$ devueltas ($3{,}000\text{ bot}$ a $\text{S/ } 0$, $57{,}000$ cobradas)**; energía sube **$+\text{S/ } 3{,}000/\text{mes}$** | Cobro neto efectivo sobre $57{,}000$ bot (p. ej. $30\text{k}$ a $\text{S/ } 5.52 + 27\text{k}$ a $\text{S/ } 6.00 = \text{S/ } 327{,}600$), absorbiendo el costo variable de las $60{,}000$ producidas y $+\text{S/ } 3{,}000$ de energía |

---

## 3. Verificación Numérica Destacada (Caso KAISEN y Caso AgroTrace)

- **Taller KAISEN:**
  - Venta bruta aparente: $50 \times \text{S/ } 700 = \text{S/ } 35{,}000$.
  - Cobro real: $25\text{ u} \times \text{S/ } 630 + 23\text{ u} \times \text{S/ } 700 = \text{S/ } 15{,}750 + \text{S/ } 16{,}100 = \text{S/ } 31{,}850$ (los $2$ sofás rechazados no generan ingreso, pero **sí consumieron $\text{S/ } 500$ de CV cada uno**).
  - Costo variable total ($50\text{ u}$ fabricadas): $50 \times \text{S/ } 500 = \text{S/ } 25{,}000$.
  - Margen operativo tras nuevos costos fijos ($\text{S/ } 8{,}600$): $\text{S/ } 31{,}850 - \text{S/ } 25{,}000 - \text{S/ } 8{,}600 = \mathbf{-\text{S/ } 1{,}750/\text{mes}}$.
- **AgroTrace:**
  - Facturación aparente de $120$ suscriptores: $120 \times \text{S/ } 350 = \text{S/ } 42{,}000$.
  - Cobro efectivo: $30(297.50) + 78(350) + 12(0) = \text{S/ } 36{,}225$ (pérdida de ingreso $= \text{S/ } 5{,}775$).
  - Egresos mensuales: $120 \times \text{S/ } 85 = \text{S/ } 10{,}200$ (CV) $+ \text{S/ } 24{,}670$ (CF efectivo) $+ \text{S/ } 4{,}256.92$ (cuota BCP) $= \text{S/ } 39{,}126.92$.
  - Resultado neto mensual tras servicio de deuda: $\text{S/ } 36{,}225 - \text{S/ } 39{,}126.92 = \mathbf{-\text{S/ } 2{,}901.92}$.
- **Lección clave de la sesión:** En todo presupuesto realista, **el costo variable se calcula sobre las unidades producidas/despachadas**, mientras que **el ingreso en caja se calcula únicamente sobre las unidades efectivamente vendidas, aceptadas y cobradas**.
