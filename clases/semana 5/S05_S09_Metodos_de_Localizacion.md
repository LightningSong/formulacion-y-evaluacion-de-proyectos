# Semana 05 — Sesión 09: Aplicando los Métodos de Localización (Cualitativo por Puntos y Transporte)

> **Archivo original:** `SEM05_SES09_ForEvalProyectos_BAMXJG.pdf` (32 diapositivas)  
> **Unidad:** Unidad 01 — Semana 05 — Sesión 09  
> **Temas:** Método cualitativo por puntos ponderados, método de transporte (programación logística) y evaluación de riesgos en localización

---

## 🗺️ Mapa Mental y Conceptual de la Sesión

```mermaid
mindmap
  root((Métodos de Localización))
    Panorama de Métodos
      Ponderación de Factores / Cualitativo por Puntos
      Centro de Gravedad
      Costo Total
      Método Cualitativo de Expertos
      Método de Transporte Distribución
    Método Cualitativo por Puntos
      1. Definir factores de evaluación
      2. Asignar peso % suma 100%
      3. Calificar cada ubicación escala 1-5
      4. Multiplicar peso x nota y sumar
    Método de Transporte
      Matriz Orígenes Oferta vs Destinos Demanda
      Objetivo: Minimizar costo logístico total
      Asignación inicial: Esquina Noroeste
      Optimización posterior: MODI o Stepping Stone
    Riesgos de Localización
      Económicos y Financieros: Inflación, costos
      Políticos y Legales: Normas, impuestos, estabilidad
      Operativos: Servicios básicos, fluctuación de costos
```

```mermaid
flowchart LR
    M1["Método Cualitativo por Puntos\n(Decisiones multicriterio subjetivos + objetivos)"] --> CMP{"Comparación de Métodos\n(Según tipo de proyecto y datos)"}
    M2["Método de Transporte\n(Minimizar costo logístico plantas -> mercados)"] --> CMP
    CMP --> RSK["Evaluación de Riesgos\n(Político-Legal · Operativo · Económico-Financiero)"]
    RSK --> DEC["✅ Selección Óptima de Ubicación"]
```

---

## 1. Logro, Caso Motivador y Conexión (Diapositivas 1–9)
* **Logro:** Analizar criterios de localización utilizando herramientas de evaluación comparativa para seleccionar la mejor ubicación según necesidades y restricciones del proyecto.
* **Caso (*Lácteos Sierra Azul: ¿Dónde producir?*):** María Quispe (Valle del Mantaro) debe ampliar capacidad para colegios y tiendas saludables, decidiendo entre seguir en el valle o mudarse a Huancayo considerando tamaño óptimo, mano de obra, cercanía a proveedores y método de evaluación.
* **Cadena de engranajes (Diapositiva 8 — *Proceso de Selección de Ubicación*):** `Evaluar Factores` $\rightarrow$ `Aplicar Métodos de Ponderación` $\rightarrow$ `Integrar Factores en el Análisis` $\rightarrow$ `Considerar Variables` $\rightarrow$ `Tomar Decisiones Estratégicas`.

---

## 2. Método Cualitativo por Puntos Ponderados (Diapositivas 10–19)
Ideal para comparar alternativas considerando criterios múltiples (cuantitativos y cualitativos).

### Flujo de 4 Pasos (Diapositiva 12)
1. **Definir Factores de Evaluación** (costos, accesibilidad, competencia, infraestructura).
2. **Asignar Pesos a los Factores** (la suma de ponderaciones debe ser $1.00$ o $100\%$).
3. **Evaluar Ubicaciones** (calificar cada alternativa en escala, ej. `1` = muy malo a `5` = excelente).
4. **Sumar Puntos Ponderados:** $\text{Puntaje}_j = \sum_i w_i \cdot c_{ij}$.

### Ejercicio Resuelto en Clase: Nuevo Campus Universitario en Lima Sur (Diapositivas 13–17)
Escala: `1` (menor) a `5` (mejor). Cálculo desarrollado completo a partir de la tabla de la diapositiva 16:

| Factor | Ponderación ($w_i$) | Villa El Salvador (VES) | Puntaje VES | San Juan de Miraflores (SJM) | Puntaje SJM | Lurín (LUR) | Puntaje LUR |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Accesibilidad y transporte | $30\%$ | $4$ | $1.20$ | $5$ | $1.50$ | $3$ | $0.90$ |
| Costo del terreno | $25\%$ | $3$ | $0.75$ | $2$ | $0.50$ | $5$ | $1.25$ |
| Cercanía a zonas residenciales | $20\%$ | $5$ | $1.00$ | $4$ | $0.80$ | $3$ | $0.60$ |
| Disponibilidad de servicios básicos | $15\%$ | $4$ | $0.60$ | $5$ | $0.75$ | $3$ | $0.45$ |
| Potencial de crecimiento | $10\%$ | $3$ | $0.30$ | $2$ | $0.20$ | $5$ | $0.50$ |
| **TOTAL PONDERADO** | **$100\%$** | — | **$3.85$** *(Ganador)* | — | **$3.75$** | — | **$3.70$** |

* **Preguntas de análisis:** (1) ¿Cuál tiene mejor puntuación? (**VES** con `3.85`); (2) ¿Cómo cambiaría la decisión si aumentamos el peso al costo del terreno o potencial de crecimiento? (Beneficiaría a **Lurín**, que tiene `5` en ambos criterios).

### Plantillas Adicionales para Práctica en Clase (Diapositiva 18–19)
* **Centro logístico de e-commerce en Lima (Ate vs. Callao vs. Chorrillos):** Factores: *Proximidad a vías ($35\%$)*, *Costo alquiler ($20\%$)*, *Mano de obra ($20\%$)*, *Seguridad ($15\%$)*, *Infraestructura ($10\%$)* (escala 1–5).

---

## 3. Método de Transporte (Diapositivas 20–24)
Modelo matemático orientado a **minimizar costos de distribución** entre orígenes (fábricas/almacenes) y destinos (mercados/centros de distribución), sujeto a capacidades de oferta y requerimientos de demanda.

```mermaid
flowchart LR
    F["🏭 Costos de Transporte\n(Combustible, mantenimiento)"] --> M["⚙️ Modelo de Transporte\nMejora Eficiencia Cadena Suministro"]
    C["⚙️ Capacidad de Producción\n(Utilización planta, MO)"] --> M
    D["🛒 Demanda del Mercado\n(Minoristas, tendencias)"] --> M
```

### Caso Resuelto en Clase: 3 Fábricas ($A, B, C$) $\rightarrow$ 4 Centros de Distribución ($X, Y, Z, W$)
**Matriz de Costos Unitarios ($\$$/unidad), Ofertas y Demandas:**

| Fábricas \ Destinos | $X$ | $Y$ | $Z$ | $W$ | **Oferta** |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **$A$** | $\$3$ | $\$1$ | $\$7$ | $\$4$ | **$300$** |
| **$B$** | $\$2$ | $\$6$ | $\$5$ | $\$9$ | **$400$** |
| **$C$** | $\$8$ | $\$3$ | $\$3$ | $\$2$ | **$500$** |
| **Demanda** | **$250$** | **$350$** | **$300$** | **$300$** | **$1200$** *(Equilibrado)* |

**Solución inicial por Método de la Esquina Noroeste (Diapositiva 22):**
| Origen $\rightarrow$ Destino | Cantidad transportada | Costo unitario ($\$$) | Costo total ($\$$) |
|:---|:---:|:---:|:---:|
| $A \rightarrow X$ | $250$ | $3$ | $750$ |
| $A \rightarrow Y$ | $50$ | $1$ | $50$ |
| $B \rightarrow Y$ | $300$ | $6$ | $1,800$ |
| $B \rightarrow Z$ | $100$ | $5$ | $500$ |
| $C \rightarrow Z$ | $200$ | $3$ | $600$ |
| $C \rightarrow W$ | $300$ | $2$ | $600$ |
| **TOTAL** | **$1,200$** | — | **$\$4,300$** |

* **Nota técnica (Diapositiva 23):** Esta solución factible inicial puede optimizarse reduciendo aún más el costo total mediante el **Método de Aproximación de Vogel / MODI** o el **Método de Stepping Stone** (ej. enviando de $B\rightarrow X$ o $A\rightarrow Y$ por menor costo marginal).
* **Discusión:** Efecto de agregar una nueva fábrica/destino y qué ocurre si oferta $\neq$ demanda (se añade origen o destino ficticio con costo `0`).

---

## 4. Comparación de Métodos, Riesgos y Casos Prácticos (Diapositivas 25–32)
* **Elección del método (Diapositiva 25):** No existe un único método universal; el **cualitativo por puntos** integra criterios multicriterio subjetivos/objetivos, mientras que el **de transporte** optimiza flujos logísticos cuantitativos.
* **3 Frentes de Riesgo en Localización (Diapositiva 26):**
  1. **Riesgos Económicos y Financieros:** Inflación, variabilidad de costos de producción/alquiler.
  2. **Riesgos Políticos y Legales:** Cambios normativos, tributarios, zonificación o estabilidad gubernamental.
  3. **Riesgos Operativos:** Continuidad de servicios básicos (luz, agua, internet) y fluctuaciones en costos operativos.

### Práctica Final — Matriz de 4 Casos (Diapositivas 27–30)
| Caso | Clasificación visual (Expansión vs. Impacto) | Alternativas | Enfoque requerido |
|:---|:---|:---|:---|
| **1. Clínica satélite "Salud Vital"** | Expansión limitada / alto impacto salud | Huancayo, Ica o Trujillo | Factores prioritarios para servicio privado ambulatorio vs. afinidad subjetiva |
| **2. Planta de bebidas naturales en el norte** | Expansión baja / impacto mínimo | Piura (insumo), Chiclayo (intermedio), Lima (mercado) | Balance peso materia prima vs. mercado y mitigación climática |
| **3. Centro distribución e-commerce** | Amplia expansión / bajo impacto directo | Ate, Lurín o Huachipa | Priorización logística y estructura de puntos ponderados |
| **4. Centro educativo rural ONG (Puno)** | Amplia expansión / alto impacto social | Tres comunidades (acceso vial vs. jóvenes vs. municipio) | Equilibrio socio-técnico y enfoque multicriterio ante donantes |
