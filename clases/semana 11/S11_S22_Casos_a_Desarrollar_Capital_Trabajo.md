# Semana 11 – Sesión 22: Casos Prácticos a Desarrollar (Ciclo de Liquidez y Capital de Trabajo)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Actividad asociada:** `S11 S22 Repaso práctico del tema revisado en clase` (22–24 oct. 2026)  
> **Archivo fuente:** `S11_S22 Casos a desarrollar.pdf` (`12` páginas – 6 casos grupales)  
> **Objetivo:** Demostrar el impacto de recortar el Capital de Trabajo frente a las salidas obligatorias de caja durante el desfase de cobranza (ciclo de conversión de efectivo).

---

## 1. Esquema de Estrés de Liquidez Evaluado

```mermaid
flowchart LR
    D0["Día 0: Inicio de Producción<br/>Salidas inmediatas de MP, MOD, CF y Cuota"] --> Desfase["Desfase de Caja<br/>(30 a 60 días de crédito a clientes<br/>o 3 meses de piloto gratuito)"]
    Desfase --> Ing["Día N: Primer Cobro Real"]
    CT["Capital de Trabajo Asignado"] --> Compare{"¿CT >= Egresos<br/>del período de espera?"}
    Compare -- Sí --> Ok["Operación continua sin cesación de pagos"]
    Compare -- No --> Quiebra["ILIQUIDEZ / QUIEBRA TÉCNICA<br/>Pese a ventas rentables en papel"]
```

---

## 2. Tabla Comparativa de Déficit de Liquidez en los 6 Casos

| Proyecto | Ingresos proyectados / Cobro | Salidas de efectivo del período crítico | Propuesta de CT recortado | Requerimiento mínimo real del período | Diagnóstico |
|---|---|---|---|---|---|
| **1. Frutiva Perú** | $60{,}000\text{ bot} \times \text{S/ } 6 = \text{S/ } 360{,}000$ a **crédito 30 días** | Mes 1: fruta $\text{S/ } 116{,}250$ + envases $\text{S/ } 75{,}000$ + otros CV $\text{S/ } 10{,}200$ + CF efec. $\text{S/ } 35{,}872$ + cuota BCP $\text{S/ } 12{,}502.36$ = **$\text{S/ } 249{,}824.36$** (excluye dep. $\text{S/ } 2{,}266$) | **$\text{S/ } 50{,}000$** | $> \text{S/ } 249{,}824.36$ en Mes 1 | **Déficit crítico de $-\text{S/ } 199{,}824.36$** antes del primer cobro |
| **2. SIGMA** | Operación socioambiental ($1{,}865.29\text{ m}^2$, $117$ plantones, inv. $\text{S/ } 26{,}583.52$) | OPEX semestral **$\text{S/ } 4{,}026.00$** ($\text{S/ } 671/\text{mes}$): CF $\text{S/ } 1{,}290$ + agua ($210.60\text{ m}^3 \times \text{S/ } 10$) & insumos = $\text{S/ } 2{,}286$ + reserva $\text{S/ } 450$ | **$\text{S/ } 1{,}000$** (asignación semestral aprobada) | $\text{S/ } 4{,}026.00$ por semestre | **Déficit de $-\text{S/ } 3{,}026$ semestral** ($-\text{S/ } 504.33/\text{mes}$) |
| **3. PROYECTADOS** | $60\%$ cap. $= 6{,}000\text{ t/año} = 500\text{ t/mes}$; **crédito clientes 60 días** | Salida mensual: CV $\text{S/ } 280{,}000$ ($\text{S/ } 560/\text{t}$) + CF efec. $\text{S/ } 184{,}811$ + cuota BCP ($\text{S/ } 14.52\text{M}$ al $12\%$ TEA) $\text{S/ } 318{,}410$ = **$\text{S/ } 783{,}221/\text{mes}$** | Bajar CT de $\text{S/ } 1{,}800{,}000$ a **$\text{S/ } 500{,}000$** | 2 meses $= \text{S/ } 1{,}566{,}442$ ($> \text{S/ } 1.56\text{M}$) | **Insolvencia inmediata:** $\text{S/ } 500\text{k}$ no cubre siquiera 1 mes; incluso $\text{S/ } 1.80\text{M}$ es el piso |
| **4. AgroTrace** | **Piloto gratis 3 meses** para $20$ productores | Salida mensual: CF efec. $\text{S/ } 23{,}170$ + cuota BCP ($\text{S/ } 119{,}958$ al $18\%$ TEA) $\text{S/ } 4{,}256.92$ + CV piloto ($20 \times \text{S/ } 70 = \text{S/ } 1{,}400$) = **$\text{S/ } 28{,}826.92/\text{mes}$** | Bajar CT de $\text{S/ } 219{,}870$ ($73.3\%$) a **$\text{S/ } 40{,}000$** | 3 meses $= \text{S/ } 86{,}480.76$ ($> \text{S/ } 86\text{k}$) | **Colapso al mes 2:** $\text{S/ } 40\text{k}$ cubren apenas $1.39$ meses del piloto gratuito |
| **5. KAISEN** | $50\text{ sofás/mes} \times \text{S/ } 700 = \text{S/ } 35{,}000/\text{mes}$ a **crédito 60 días** | Salida mensual: MP $\text{S/ } 13{,}500$ + MOD $\text{S/ } 1{,}500$ + CF efec. $\text{S/ } 7{,}050$ = **$\text{S/ } 22{,}050/\text{mes}$** | Bajar CT de $\text{S/ } 22{,}000$ a **$\text{S/ } 5{,}000$** | 2 meses $= \text{S/ } 44{,}100$ ($> \text{S/ } 44\text{k}$) | **Paralización por falta de insumos:** $\text{S/ } 5\text{k}$ representa apenas $11.3\%$ del desfase real |
| **6. Los Carnívoros** | $2{,}592\text{ t/año}$; ciclo de caja $= 1.5 + 3 + 30 - 7 = \mathbf{27.5\text{ días}}$ | Inv. $\text{S/ } 13{,}731{,}269$, deuda $60\%$ ($\text{S/ } 8{,}238{,}761$ al $14\%$ TEA): cuota $\text{S/ } 188{,}194/\text{mes}$ + OPEX efec. ($\text{S/ } 53{,}145{,}941/\text{año} = \text{S/ } 4{,}428{,}828.42/\text{mes}$) = **$\text{S/ } 4{,}617{,}022.42/\text{mes}$** | Bajar CT base $\text{S/ } 4{,}059{,}759$ ($29.6\%$) a **$\text{S/ } 1{,}000{,}000$** | Mes 1 $> \text{S/ } 4.61\text{M}$ (ciclo $27.5\text{ d}$ requiere CT base $\approx \text{S/ } 4.06\text{M}$) | **Ruptura total de cadena de pagos:** $\text{S/ } 1\text{M}$ cubre menos de $1$ semana de operación |

---

## 3. Gráfico Comparativo: CT Propuesto vs. Necesidad Real

```mermaid
xychart-beta
    title "Capital de Trabajo Propuesto vs. Requerimiento del Ciclo Crítico (Miles de S/)"
    x-axis ["Frutiva M1", "SIGMA 6M", "AgroTrace 3M", "KAISEN 2M", "PROYECT. 2M", "Carnív. M1"]
    y-axis "Miles de S/ (escala lineal truncada o comparativa)" 0 --> 4700
    bar [50, 1, 40, 5, 500, 1000]
    line [249.8, 4.03, 86.5, 44.1, 1566.4, 4617.0]
```

> *(Nota visual: barras = capital de trabajo propuesto tras el recorte; línea = egresos mínimos reales del ciclo de espera antes del primer cobro efectivo).*

---

## 4. Cálculos Detallados por Caso

1. **Frutiva Perú:** No incluir depreciación ($\text{S/ } 2{,}266/\text{mes}$) en el flujo de salidas es correcto contablemente porque la depreciación no consume caja; aun así, las salidas en efectivo del Mes 1 ascienden a $\text{S/ } 249{,}824.36$, imposibles de cubrir con una reserva de $\text{S/ } 50{,}000$ mientras las facturas por $\text{S/ } 360{,}000$ vencen a 30 días. Medidas viables: exigir $50\%$ al contado o descuento por pronto pago, negociar crédito de 30 días con proveedores de fruta/envases o estructurar línea de capital de trabajo (*factoring*).
2. **SIGMA:** Sin ingresos comerciales propios en fase inicial, el OPEX de agua ($210.60\text{ m}^3 \times \text{S/ } 10 = \text{S/ } 2{,}106$) más insumos ($\text{S/ } 180$), costos fijos ($\text{S/ } 1{,}290$) y reserva ($\text{S/ } 450$) exige $\text{S/ } 4{,}026.00$ semestrales ($\text{S/ } 671/\text{mes}$). Con $\text{S/ } 1{,}000$, solo se cubren ~$1.49\text{ meses}$, poniendo en riesgo los $117$ plantones.
3. **PROYECTADOS:** A $60\%$ de capacidad ($500\text{ t/mes}$), el costo variable es $\text{S/ } 560/\text{t} \times 500 = \text{S/ } 280{,}000/\text{mes}$, sumado a $\text{S/ } 184{,}811$ de CF en efectivo y $\text{S/ } 318{,}410$ de cuota BCP ($= \text{S/ } 783{,}221/\text{mes}$). Con cobranza a 60 días se requieren $\text{S/ } 1{,}566{,}442$ de colchón operativo; reducir el CT a $\text{S/ } 500{,}000$ provoca incumplimiento bancario inmediato.
4. **AgroTrace:** El $73.3\%$ de la inversión inicial ($\text{S/ } 219{,}870$) es justamente su **pista de aterrizaje (*runway*)** para absorber un piloto gratuito de 3 meses y los primeros meses de rampa comercial. Recortarlo a $\text{S/ } 40{,}000$ deja al equipo sin liquidez antes de terminar los 90 días de piloto ($\text{S/ } 86{,}480.76$).
5. **KAISEN:** Vender $50$ sofás a $\text{S/ } 700$ a $60\text{ días}$ genera cuentas por cobrar de $\text{S/ } 70{,}000$ acumuladas al mes 2, mientras los egresos en efectivo suman $\text{S/ } 22{,}050/\text{mes}$ ($\text{S/ } 44{,}100$ en 2 meses). Recortar a $\text{S/ } 5{,}000$ detiene la producción en la semana 1.
6. **Los Carnívoros:** El cálculo del ciclo de conversión de efectivo es:
   $$\text{CCE} = \text{PPI}\ (1.5\text{ d}) + \text{Proceso/Cobro?}\ (3\text{ d} + 30\text{ d}) - \text{PPP}\ (7\text{ d}) = 27.5\text{ días}$$
   Sobre un OPEX diario en efectivo de $\frac{\text{S/ } 53{,}145{,}941}{360} \approx \text{S/ } 147{,}627.61/\text{día}$, $27.5\text{ días}$ explican exactamente el requerimiento base de $\text{S/ } 4{,}059{,}759$ ($27.5 \times \text{S/ } 147{,}627.61 \approx \text{S/ } 4{,}059{,}759$). Bajarlo a $\text{S/ } 1{,}000{,}000$ es financieramente inviable.
