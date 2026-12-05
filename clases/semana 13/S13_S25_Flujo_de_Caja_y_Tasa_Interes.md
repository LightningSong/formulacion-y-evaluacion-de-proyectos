# Semana 13 – Sesión 25: Flujo de Caja, Fuentes de Financiamiento y Tasa de Interés

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 3 – Estudio Económico y Evaluación del Proyecto  
> **Archivo fuente:** `SEM13_SES25_ForEvalProyectos.pdf` (`36` diapositivas)  
> **Temas:** Estructura del flujo de caja, fuentes de financiamiento, costo financiero (simple vs. compuesto) e impacto del servicio de deuda en el punto de equilibrio.

---

## 1. Logro, Motivación y Mapa Mental

- **Logro:** Analizar la estructura del flujo de caja del proyecto incorporando fuentes de financiamiento y el efecto de la tasa de interés (simple vs. compuesta y comisiones de desembolso) en la liquidez mensual y en el punto de equilibrio operativo.
- **Caso introductorio — María (*Cafetería artesanal*):** Inversión requerida de $\text{S/ } 50{,}000$ (aporte propio de $\text{S/ } 20{,}000$ + préstamo bancario por $\text{S/ } 30{,}000$). Evalúa dos propuestas de financiamiento: **Opción A al $12\%$ interés simple** vs. **Opción B al $10\%$ interés compuesto**, mostrando que elegir sin calcular cuotas reales ni comisiones distorsiona la caja desde el mes 1.

```mermaid
mindmap
  root((Flujo de Caja y Tasa de Interés))
    Fuentes de Financiamiento
      1. Capital propio / Socios
      2. Deuda bancaria / Microfinanzas
      3. Leasing / Arrendamiento financiero
      4. Fondos concursables / Inversionistas ángel
      5. Crédito de proveedores / Factoring
    Financiamiento Neto Inicial
      Monto bruto - comisiones y costos de emisión
      Ejemplo: 80k + 180k(2% com.) + 40k = S/ 296,400
    Tasas de Interés
      Interés Simple: I = P * r * t
      Interés Compuesto: M = P * (1 + r)^t
      TEA vs TCEA (costo efectivo total)
    Impacto en Flujo de Caja
      Tabla mensual de 12 meses
      Elevación del Punto de Equilibrio con cuota de deuda
```

---

## 2. Fuentes de Financiamiento Según Ciclo de Vida del Proyecto

| Etapa del ciclo de vida | Necesidad principal | Fuentes más adecuadas |
|---|---|---|
| **Preinversión / Prototipo (Semilla)** | Validación técnica, MVPs, estudios | Capital propio, FFF (*Friends, Family & Fools*), fondos concursables estatales (ProInnóvate) |
| **Puesta en marcha (Inversión inicial)** | Infraestructura, maquinaria, licencias, CT | Aporte de socios + préstamo bancario comercial o leasing de activos |
| **Operación y crecimiento** | Capital de trabajo, inventarios, cobranzas | Líneas de crédito, *factoring*, crédito de proveedores |
| **Expansión / Escalamiento** | Nuevas plantas, automatización, mercados | Capital privado (*Venture Capital / Private Equity*), bonos corporativos |

---

## 3. Financiamiento Neto y Comparación Simple vs. Compuesto

### 3.1 Cálculo de Financiamiento Neto Disponible (Ejemplo de Clase)

| Fuente | Monto nominal | Deducción / Comisión | Monto neto recibido |
|---|---|---|---|
| Aporte propio de socios | $\text{S/ } 80{,}000$ | $\text{S/ } 0$ | $\text{S/ } 80{,}000$ |
| Préstamo bancario | $\text{S/ } 180{,}000$ | $2\%$ comisión desembolso ($-\text{S/ } 3{,}600$) | $\text{S/ } 176{,}400$ |
| Línea complementaria / socio estratégico | $\text{S/ } 40{,}000$ | $\text{S/ } 0$ | $\text{S/ } 40{,}000$ |
| **Financiamiento neto disponible** | **$\text{S/ } 300{,}000$** | **$-\text{S/ } 3{,}600$** | **$\text{S/ } 296{,}400$** |

> **Regla práctica:** Si el proyecto exige exactamente $\text{S/ } 300{,}000$ líquidos en $t = 0$, la comisión de desembolso deja un faltante de $\text{S/ } 3{,}600$ que debe cubrirse o solicitar un préstamo bruto ajustado.

### 3.2 Interés Simple vs. Interés Compuesto (Ejemplo $\text{S/ } 10{,}000$ al $10\%$ por 2 años)

| Régimen | Fórmula | Monto al Año 1 | Monto al Año 2 | Interés total |
|---|---|---|---|---|
| **Interés Simple** | $M = P(1 + r \cdot t)$ | $\text{S/ } 11{,}000$ | **$\text{S/ } 12{,}000$** | $\text{S/ } 2{,}000$ |
| **Interés Compuesto** | $M = P(1 + r)^t$ | $\text{S/ } 11{,}000$ | **$\text{S/ } 12{,}100$** | $\text{S/ } 2{,}100$ |

---

## 4. Tabla Práctica de Flujo de Caja Mensual (12 Meses) con Servicio de Deuda

**Parámetros del caso integrado en clase:**
- Precio de venta unitario ($P$): **$\text{S/ } 21.50$**
- Costo variable unitario ($CVU$): **$\text{S/ } 7.00$** $\Rightarrow$ Margen de contribución unitario $= \text{S/ } 14.50$
- Volumen base promedio ($Q$): $\approx 154\text{ unidades/mes}$ (con estacionalidad mensual en los meses 4 y 10)
- Costos fijos operativos ($CF$): **$\text{S/ } 1{,}540/\text{mes}$**
- Cuota mensual de préstamo bancario (aplicada en meses $3$ al $12$): **$\text{S/ } 500/\text{mes}$**

### Impacto directo en el Punto de Equilibrio (PE):

$$
PE_{\text{sin deuda}} = \frac{1{,}540}{21.50 - 7.00} = \frac{1{,}540}{14.50} \approx \mathbf{106.2 \rightarrow 107\text{ u/mes}}
$$

$$
PE_{\text{con deuda}} = \frac{1{,}540 + 500}{21.50 - 7.00} = \frac{2{,}040}{14.50} \approx \mathbf{140.7 \rightarrow 141\text{ u/mes}}
$$

- **Resultado de caja en los 12 meses del ejemplo:**
  - Meses $1$–$2$: Sin cuota de deuda (periodo de gracia).
  - Meses $3$–$12$: Con cuota de $\text{S/ } 500/\text{mes}$, el umbral mínimo de equilibrio salta de **$107$ a $141$ unidades/mes** ($+31.8\%$).
  - Meses críticos de estacionalidad baja: **Mes 4** registra flujo neto de **$-\text{S/ } 39.00$** y **Mes 10** registra **$-\text{S/ } 82.50$**.
  - **Flujo acumulado neto de los 12 meses:** **$+\text{S/ } 3{,}273.00$**, mostrando que aunque el año cierra positivo, la reserva de caja debe cubrir los valles de liquidez de los meses 4 y 10.

```mermaid
xychart-beta
    title "Efecto del Préstamo en Punto de Equilibrio (Unidades/mes)"
    x-axis ["Sin Deuda (Mes 1-2)", "Con Cuota S/500 (Mes 3-12)", "Demanda Base"]
    y-axis "Unidades mensuales" 0 --> 170
    bar [107, 141, 154]
```

---

## 5. Preguntas de Debate de Cierre

1. ¿Por qué un proyecto con flujo anual positivo (ej. $+\text{S/ } 3{,}273$ en 12 meses) puede enfrentar incumplimiento bancario en meses específicos como el **Mes 4 ($-\text{S/ } 39$)** o el **Mes 10 ($-\text{S/ } 82.50$)**?
2. Al evaluar dos alternativas de crédito, ¿por qué comparar únicamente las tasas nominales ("$12\%$ vs $10\%$") resulta insuficiente frente al análisis de **cuota mensual, régimen de capitalización y comisiones de desembolso**?
