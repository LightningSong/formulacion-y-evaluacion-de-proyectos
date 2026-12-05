# Semana 13 – Sesión 25: Casos Prácticos a Desarrollar (Opción A Interés Simple vs. Opción B Compuesto + Comisión)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S13 S25 Repaso práctico del tema revisado en clase` (3 nov. 2026)  
> **Archivo fuente:** `S13_S25 Casos a desarrollar.pdf` *(encabezado interno impreso `S12_S24` por plantilla, asignado en Semana 13 Sesión 25 — `12` páginas, 6 casos)*  
> **Eje de decisión:** Comparar préstamos entre **Opción A (interés simple sin comisión de desembolso)** y **Opción B (interés compuesto TEA + cuota mensual fija + comisión inicial de $2\%$–$3\%$)**, evaluando liquidez neta recibida en $t = 0$, carga mensual de caja y costo financiero total.

---

## 1. Esquema de Comparación Financiera

```mermaid
flowchart TB
    L["Necesidad de Préstamo P"] --> OA["Opción A: Interés Simple<br/>• 0% comisión en t=0 (100% líquido)<br/>• Cuota mensual nominal más alta<br/>• Mayor interés total acumulado"]
    L --> OB["Opción B: Interés Compuesto (TEA)<br/>• Descuenta 2%–3% comisión en t=0<br/>• Cuota mensual fija menor<br/>• Menor desembolso por intereses si se fondea la comisión"]
    OA & OB --> Eval["Evaluar: 1) ¿Alcanza el neto en t=0?<br/>2) ¿Cuál protege mejor el flujo operativo mensual?"]
```

---

## 2. Tabla Comparativa de los 6 Casos de Financiamiento

| Proyecto | Monto y Plazo | Opción A (Interés Simple, $0\%$ com.) | Opción B (Compuesto TEA + Comisión) | Diferencia Clave (A vs. B) |
|---|---|---|---|---|
| **1. Los Carnívoros** | $\text{S/ } 1{,}200{,}000$ | $15\%$ simple $\Rightarrow$ cuota **$\text{S/ } 65{,}000/\text{mes}$**; neto $t_0 = \text{S/ } 1{,}200{,}000$ | $13.5\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 57{,}350/\text{mes}$** $+ 2\%$ com. ($-\text{S/ } 24{,}000 \Rightarrow$ neto $\text{S/ } 1{,}176{,}000$) | B ahorra **$\text{S/ } 7{,}650/\text{mes}$** en caja mensual, pero exige cubrir $\text{S/ } 24{,}000$ iniciales de comisión |
| **2. KAISEN** | $\text{S/ } 50{,}000$ | $14\%$ simple $\Rightarrow$ cuota **$\text{S/ } 2{,}666.67/\text{mes}$**; neto $t_0 = \text{S/ } 50{,}000$ | $12\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 2{,}330/\text{mes}$** $+ 2.5\%$ com. ($-\text{S/ } 1{,}250 \Rightarrow$ neto $\text{S/ } 48{,}750$) | B reduce la cuota en **$\text{S/ } 336.67/\text{mes}$**; en 24m ahorra $\text{S/ } 8{,}080$ brutos vs $\text{S/ } 1{,}250$ de comisión |
| **3. AgroTrace** | $\text{S/ } 120{,}000$ a $36\text{ meses}$ | $16\%$ simple $\Rightarrow$ cuota **$\text{S/ } 4{,}933.33/\text{mes}$** ($\frac{120\text{k}(1+0.48)}{36}$); total pagado $\text{S/ } 177{,}600$ | $18\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 4{,}256.92/\text{mes}$** $+ 2.5\%$ com. ($-\text{S/ } 3{,}000 \Rightarrow$ neto $\text{S/ } 117{,}000$) | Pese a tasa nominal $18\%$ vs $16\%$, el **interés simple sobre saldo inicial** encarece la cuota A en **$\text{S/ } 676.41/\text{mes}$** ($+\text{S/ } 24{,}350.76$ en 36m) |
| **4. PROYECTADOS** | $\text{S/ } 3{,}000{,}000$ a $36\text{ meses}$ | $15\%$ simple $\Rightarrow$ cuota **$\text{S/ } 120{,}833.33/\text{mes}$** ($\frac{3\text{M}(1+0.45)}{36}$); total pagado $\text{S/ } 4{,}350{,}000$ | $13.5\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 100{,}500/\text{mes}$** $+ 2\%$ com. ($-\text{S/ } 60{,}000 \Rightarrow$ neto $\text{S/ } 2{,}940{,}000$) | B ahorra **$\text{S/ } 20{,}333.33/\text{mes}$** ($\text{S/ } 732{,}000$ en cuotas en 36m vs $\text{S/ } 60{,}000$ de comisión) |
| **5. SIGMA** | $\text{S/ } 15{,}000$ a $24\text{ meses}$ | $12\%$ simple $\Rightarrow$ cuota **$\text{S/ } 775/\text{mes}$** ($\frac{15\text{k}(1+0.24)}{24}$); total $\text{S/ } 18{,}600$ | $14\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 720/\text{mes}$** $+ 3\%$ com. ($-\text{S/ } 450 \Rightarrow$ neto $\text{S/ } 14{,}550$) | B libera **$\text{S/ } 55/\text{mes}$** en 24m ($\text{S/ } 1{,}320$ brutos vs $\text{S/ } 450$ com. = ahorro neto $\text{S/ } 870$) |
| **6. Frutiva Perú** | $\text{S/ } 500{,}000$ a $36\text{ meses}$ | $15\%$ simple $\Rightarrow$ cuota **$\text{S/ } 20{,}138.89/\text{mes}$** ($\frac{500\text{k}(1+0.45)}{36}$); total $\text{S/ } 725{,}000$ | $14\%$ TEA $\Rightarrow$ cuota **$\text{S/ } 17{,}080/\text{mes}$** $+ 2.5\%$ com. ($-\text{S/ } 12{,}500 \Rightarrow$ neto $\text{S/ } 487{,}500$) | B ahorra **$\text{S/ } 3{,}058.89/\text{mes}$** ($\text{S/ } 110{,}120$ en 36m frente a $\text{S/ } 12{,}500$ de comisión) |

---

## 3. Diagnóstico Crítico Transversal

1. **La trampa del "Interés Simple flat":** En los $6$ casos, la Opción A cobra interés simple sobre el **capital inicial original durante todo el plazo** ($I = P \cdot r \cdot n$) en lugar de calcular intereses sobre el saldo amortizado decreciente. Por ello, **incluso cuando la tasa TEA de la Opción B es numéricamente mayor ($18\%$ vs $16\%$ en AgroTrace o $14\%$ vs $12\%$ en SIGMA), la cuota mensual de la Opción B resulta significativamente menor**.
2. **El ajuste necesario en $t = 0$ (Financiamiento Neto):** Al elegir la Opción B, la empresa recibe $P \times (1 - c)$ líquido; para no desfinanciar la inversión física ni el capital de trabajo, debe:
   - Solicitar un monto bruto ajustado $P_{\text{bruto}} = \frac{P_{\text{requerido}}}{1 - c}$, o
   - Cubrir la comisión del $2\%$–$3\%$ con aporte de socios o reserva de caja disponible en $t = 0$.
