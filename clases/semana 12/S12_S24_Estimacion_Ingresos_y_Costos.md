# Semana 12 – Sesión 24: Estimación de Ingresos y Costos del Proyecto

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM12_SES24_ForEvalProyectos.pdf` (`36` diapositivas)  
> **Temas:** Clasificación detallada de costos, CapEx vs. OpEx, impuestos/contingencias e integración al flujo de caja con supuestos inflacionarios.

---

## 1. Caso Introductorio y Clasificación de Conceptos

- **Caso motivador — Andrés (*Taller de impresión 3D*):** Al proyectar su negocio, confundió inversiones en equipos con costos recurrentes y subestimó materiales, electricidad, desperdicios e impuestos, generando distorsiones al armar el flujo de caja.
- **Mapa conceptual de la sesión:**

```mermaid
mindmap
  root((Estimación de Ingresos y Costos))
    Taxonomía de Costos
      Directos vs Indirectos
      Fijos vs Variables
      CapEx (Capital) vs OpEx (Operación)
    Partidas Especiales
      Impuestos (IGV e Impuesto a la Renta)
      Intereses y Financiación
      Contingencias (5% a 10%)
    Integración al Flujo de Caja
      Flujo Neto = Ingresos - CF - CV
      Inclusión de inflación (+5%)
      Análisis de escenarios (Simulación)
```

### 1.1 Tablas Ejemplo Presentadas en Clase (SST y Almacenes)

- **Ejemplo Seguridad y Salud en el Trabajo (SST):** Presupuestación comparativa por rubros de prevención/implementación ($\text{S/ } 90{,}000$, $\text{S/ } 36{,}000$, $\text{S/ } 64{,}000$, $\text{S/ } 30{,}000$).
- **Ejemplo Gestión de Almacenes:** Costeo diferenciado de infraestructura/operación logística ($\text{S/ } 48{,}000$, $\text{S/ } 200{,}000$, $\text{S/ } 36{,}000$, $\text{S/ } 96{,}000$).

### 1.2 Ejercicio de Clasificación de 21 Ítems en Clase

Durante la sesión se clasifica una matriz de **$21$ ítems** empresariales distinguiendo entre:
- **Costos Directos** (atribuibles directamente al bien/servicio: materia prima directa, operarios de línea, envases) vs. **Costos Indirectos** (supervisión, energía general, mantenimiento de planta, depreciación administrativa).
- **CapEx (*Capital Expenditure*):** Adquisición o mejora de activos de capital de larga duración.
- **OpEx (*Operating Expenditure*):** Desembolsos continuos necesarios para sostener la operación diaria.

---

## 2. CapEx vs. OpEx, Impuestos y Contingencias

| Criterio | CapEx (Gasto de Capital) | OpEx (Gasto Operativo) |
|---|---|---|
| **Momento** | Usualmente en $t = 0$ o ampliaciones programadas | Recurrente durante todo el horizonte $t = 1 \dots n$ |
| **Naturaleza** | Maquinaria, infraestructura, ERP, terrenos | Sueldos, insumos, servicios básicos, alquileres |
| **Impacto fiscal** | Se deduce gradualmente vía depreciación/amortización | Se deduce en el ejercicio en que se devenga |

**Componentes críticos a no omitir:**
- **Impuestos:** Separación del **IGV** (efecto en liquidez/crédito fiscal) y cálculo del **Impuesto a la Renta (IR)** sobre utilidad tributaria (considerando el escudo fiscal de depreciación e intereses).
- **Financiación:** Servicio de deuda (amortización + intereses).
- **Contingencias:** Reserva explícita recomendada entre **$5\%$ y $10\%$** sobre costos estimados para absorber variaciones técnicas o de mercado.

---

## 3. Integración Numérica al Flujo de Caja e Inflación

### 3.1 Ejemplo Base Resuelto (sin ajuste)

| Parámetro | Valor |
|---|---|
| Volumen de ventas ($Q$) | $500\text{ unidades}$ |
| Precio unitario ($P$) | $50\text{ UM}$ |
| **Ingresos totales** | **$25{,}000\text{ UM}$** |
| Costos fijos ($CF$) | $5{,}000\text{ UM}$ |
| Costos variables ($CV$) | $15{,}000\text{ UM}$ ($30\text{ UM/u}$) |
| **Flujo de caja neto operativo** | **$25{,}000 - 5{,}000 - 15{,}000 = 5{,}000\text{ UM}$** |

- **Efecto de supuestos macroeconómicos:** Si se aplica una **inflación proyectada del $+5\%$** solo a los costos o sin trasladarla proporcionalmente al precio, el flujo neto se estrecha rápidamente si no existe cláusula de indexación o eficiencia operativa.

---

## 4. Simulación Práctica — *Restaurante* y Sus 3 Casos de Variación

### Escenario Base (*Restaurante*):
- Ventas: $400\text{ comidas} \times 25\text{ UM} = 10{,}000\text{ UM}$.
- Costos fijos: $6{,}000\text{ UM}$.
- Costos variables: $400 \times 15\text{ UM/u} = 6{,}000\text{ UM}$.
- **Flujo Neto Base:** $10{,}000 - 6{,}000 - 6{,}000 = \mathbf{-2{,}000\text{ UM}}$ (**pérdida mensual operativa**; el margen de contribución $25 - 15 = 10\text{ UM/comida} \times 400 = 4{,}000$ no cubre los $6{,}000$ de CF).

### Análisis de Sensibilidad (Casos 1, 2 y 3 en Sesión):
El taller evalúa tres variaciones sobre este caso base:
1. **Caso 1 (Escenario volumen / demanda):** Necesidad de superar el punto de equilibrio operativo ($Q^* = \frac{6{,}000}{25 - 15} = 600\text{ comidas/mes}$).
2. **Caso 2 (Escenario precios e ingresos):** Ajuste de ticket promedio o mezcla de platos de mayor margen.
3. **Caso 3 (Escenario reducción de costos):** Optimización de compras/mermas para bajar el $CVU < 15\text{ UM}$ o estructura fija $< 6{,}000\text{ UM}$.

```mermaid
xychart-beta
    title "Restaurante Base vs. Punto de Equilibrio (UM)"
    x-axis ["Base (400 u)", "PE (600 u)", "Objetivo Superávit (750 u)"]
    y-axis "Unidades Monetarias (UM)" -3000 --> 19000
    bar [10000, 15000, 18750]
    line [-2000, 0, 1500]
```

---

## 5. Actividad Final — Preguntas para Debatir

1. ¿Qué riesgos asume un evaluador de proyectos cuando incluye partidas con alta incertidumbre sin contemplar un porcentaje de **contingencia ($5\%$–$10\%$)** ni sensibilidad por inflación?
2. ¿Cómo afecta confundir un gasto **CapEx** como **OpEx** (o viceversa) en el cálculo de utilidades del primer año, impuestos y flujo de caja libre?
