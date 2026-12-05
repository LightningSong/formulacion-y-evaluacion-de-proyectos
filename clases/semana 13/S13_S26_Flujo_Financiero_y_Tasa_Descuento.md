# Semana 13 – Sesión 26: Flujo de Financiamiento Neto, Flujo Financiero y Tasa de Descuento

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM13_SES26_ForEvalProyectos.pdf` (`40` diapositivas)  
> **Temas:** Construcción del Flujo Económico vs. Flujo Financiero, Valor Presente ($VP$), Tasa de Descuento ($COK/r$), estacionalidad e introducción al VAN.

---

## 1. Propósito de la Sesión y Caso Introductorio

- **Logro:** Calcular e interpretar el **flujo de financiamiento neto**, diferenciar el **flujo económico** del **flujo financiero** del inversionista, y aplicar la **tasa de descuento** para traer flujos futuros a valor presente.
- **Caso motivador — Natalia y Franco (*Snacks saludables*):** Inversión inicial de $\text{S/ } 180{,}000$ con flujos proyectados de $\text{S/ } 60{,}000/\text{año}$ durante $4\text{ años}$. En términos nominales suman $\text{S/ } 240{,}000 > \text{S/ } 180{,}000$, lo que aparenta ganancia de $\text{S/ } 60{,}000$; sin embargo, al aplicar el valor del dinero en el tiempo (tasa de descuento) y evaluar alternativas de financiamiento, el valor presente neto real cambia drásticamente la decisión.

```mermaid
mindmap
  root((Flujo Financiero y Tasa de Descuento))
    Flujo Económico
      Evalúa el proyecto puro sin deuda
      Foco en la rentabilidad operativa del negocio
    Flujo de Financiamiento Neto (FFN)
      Entradas: Préstamos + Aportes
      Salidas: Intereses + Amortización + Dividendos
      Ejemplo: 50k + 30k - 4k - 10k - 2k = $64,000
    Flujo Financiero (del Inversionista)
      Flujo Económico + Flujo Financiamiento Neto
      Mide retorno real sobre capital propio invertido
    Tasa de Descuento (COK / WACC)
      VP = Fn / (1 + r)^n
      Conversión de tasas anual a trimestral
      Base del Valor Actual Neto (VAN)
```

---

## 2. Flujo de Financiamiento Neto (Ejemplo Resuelto en Clase)

| Movimiento del periodo | Tipo de flujo | Monto |
|---|---|---|
| Desembolso de préstamo bancario recibido | $(+)$ Entrada | $+\$50{,}000$ |
| Aporte de capital de inversionistas/socios | $(+)$ Entrada | $+\$30{,}000$ |
| Pago de intereses del periodo | $(-)$ Salida | $-\$4{,}000$ |
| Reembolso / amortización de capital del préstamo | $(-)$ Salida | $-\$10{,}000$ |
| Pago de dividendos / retribución a accionistas | $(-)$ Salida | $-\$2{,}000$ |
| **Flujo de Financiamiento Neto** | **Saldo** | **$+\$64{,}000$** |

---

## 3. Valor del Dinero en el Tiempo y Tasa de Descuento

### 3.1 Fórmula Fundamental del Valor Presente ($VP$)

$$
VP = \frac{F_n}{(1 + r)^n}
$$

Donde $F_n$ es el flujo futuro en el periodo $n$ y $r$ es la tasa de descuento del periodo.

- **Ejemplo rápido de clase:** Un flujo futuro de $\text{S/ } 43{,}000$ recibido al cabo de $n = 1\text{ año}$ descontado a $r = 10\%$ vale hoy:

$$
VP = \frac{43{,}000}{(1 + 0.10)^1} = \mathbf{\text{S/ } 39{,}090.91}
$$

---

## 4. Ejemplo Guiado: *Línea de Empaque Automatizada* (3 Escenarios de Deuda)

**Datos base del caso en clase:**
- Inversión en maquinaria (Flujo Económico $t_0$): $-\text{S/ } 20{,}000$
- Flujo operativo en $t_1$: $+\text{S/ } 40{,}000$
- Tasa de descuento: $r = 10\%$
- Financiamiento en Escenario Base: Préstamo en $t_0$ de $+\text{S/ } 15{,}000$ al $10\%$ anual $\Rightarrow$ devolución total en $t_1 = -\text{S/ } 16{,}500$ ($15{,}000$ capital $+ 1{,}500$ interés).

| Concepto | $t = 0$ | $t = 1$ | Valor Presente Neto ($r = 10\%$) |
|---|---|---|---|
| **Flujo Económico (Proyecto Puro)** | $-\text{S/ } 20{,}000$ | $+\text{S/ } 40{,}000$ | $\frac{40{,}000}{1.10} - 20{,}000 = 36{,}363.64 - 20{,}000 = \mathbf{+\text{S/ } 16{,}363.64}$ |
| **Flujo de Financiamiento Neto** | $+\text{S/ } 15{,}000$ | $-\text{S/ } 16{,}500$ | $\frac{-16{,}500}{1.10} + 15{,}000 = -15{,}000 + 15{,}000 = \mathbf{\text{S/ } 0.00}$ |
| **Flujo Financiero (Inversionista)** | **$-\text{S/ } 5{,}000$** | **$+\text{S/ } 23{,}500$** | $\frac{23{,}500}{1.10} - 5{,}000 = 21{,}363.64 - 5{,}000 = \mathbf{+\text{S/ } 16{,}363.64}$ |

> **Observación financiera fundamental (3 escenarios de deuda presentados):** Cuando el costo de la deuda ($10\%$) coincide con la tasa de descuento ($10\%$, sin impuestos), el **VAN del proyecto no cambia ($\text{S/ } 16{,}363.64$) en los tres niveles de apalancamiento**; sin embargo, al requerirse menos aporte propio inicial en $t_0$ ($5\text{k}$ vs $20\text{k}$), cambia el riesgo financiero y el retorno relativo sobre el capital aportado.  
> **Prompts de IA Generativa integrados en la diapositiva:** Se incluye un flujo sugerido de consulta con IA para simular un **shock del $25\%$** sobre las variables del proyecto y contrastar resiliencia del flujo financiero.

---

## 5. Ejercicio Integrador Estacional y Caso *La Granja de Temporada*

### 5.1 Flujo Trimestral Estacional (Verano / Otoño / Invierno / Primavera)

- **Conversión de tasa anual a trimestral:**
  $$r_{\text{trim}} = (1 + 0.10)^{1/4} - 1 \approx \mathbf{2.41\%\text{ trimestral}}$$
- **Resultados mostrados en sesión:**
  - Suma nominal de los flujos trimestrales de las 4 estaciones: **$\$2{,}000$**
  - Suma de flujos descontados a valor presente ($r_{\text{trim}} = 2.41\%$): **$VP \approx \$1{,}873$** (evidenciando pérdida de valor nominal de $\$127$ por diferimiento temporal a lo largo del año).

### 5.2 Caso Integrador — *La Granja de Temporada* (Ana y Damián)
Proyecto agropecuario con fuerte componente estacional entre trimestres, utilizado en clase para ejercitar la proyección trimestral de ingresos/egresos, conversión de tasa equivalente y descuento a valor presente antes de decidir financiamiento.

---

## 6. Actividad Final — Preguntas para Debatir

1. ¿En qué situaciones concretas el **flujo financiero** puede mostrar una perspectiva distinta (más favorable o más riesgosa) que el **flujo económico**?
2. ¿Por qué no deben sumarse directamente flujos monetarios ocurridos en distintos trimestres o años (ej. Verano vs. Primavera) sin convertirlos primero mediante una **tasa de descuento equivalente**?
