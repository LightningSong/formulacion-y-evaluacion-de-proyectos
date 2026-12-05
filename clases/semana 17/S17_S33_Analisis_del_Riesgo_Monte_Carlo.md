# Semana 17 – Sesión 33: Análisis del Riesgo del Proyecto y Simulación de Monte Carlo

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 4 – Análisis de Riesgos e Incertidumbre en el Proyecto  
> **Archivo fuente vigente:** `SEM17_SES33_ForEvalProyectos.pdf` (`46` diapositivas | actualizado en UTP+class el `2026-12-01 18:17:45`, reemplaza la versión inicial `SEM17_SESION33_ForEvalProyectos.pdf` de `36` diapositivas)  
> **Recurso multimedia vinculado:** `S17 S33 Video Caso Integrador` — archivo `S17_S33 Riesgos__Proyecto_Lima.mp4` (`6 min 11 s` / `371 s` | publicado el `2026-12-01 18:20:19` | enlace en plataforma: `https://vimeo.com/1251855881/63b3952f69`). *(Nota: este repositorio documenta los metadatos y el caso integrador presentado en las diapositivas 6–7 y 39–43; el audio/video de Vimeo no ha sido transcrito aparte).*

---

## 1. Propósito de la Sesión y Caso Motivador

- **Logro:** Al finalizar la sesión, el estudiante aplica el **método de simulación de Monte Carlo** para el análisis de riesgos en proyectos de inversión, comprendiendo su importancia para la toma de decisiones bajo incertidumbre y la identificación de riesgos potenciales.
- **Caso motivador e integrador — *Distribuciones Médicas del Pacífico S.A.C.* (Lima):**
  - Evalúa implementar un centro de distribución farmacéutico (alquiler/acondicionamiento de almacén, equipos de refrigeración, sistema de inventarios, personal y transporte).
  - Aunque los indicadores financieros base son favorables, la gerente general (**Patricia Rojas**) y el gerente financiero advierten cinco focos de incertidumbre: ventas dependientes de clientes aún sin contrato, posible retraso de $30\text{–}60$ días en entrega de equipos de refrigeración, alza de tarifas logísticas/combustible, falla del sistema de refrigeración con pérdida de productos, y trabajos adicionales en adecuación del almacén.
  - **Enseñanza:** No basta listar problemas generales; se debe analizar probabilidad, impacto, priorización, respuesta, indicadores de seguimiento y simulación cuantitativa (Monte Carlo) antes de recomendar aprobar, aprobar con condiciones, modificar o postergar la inversión.

```mermaid
mindmap
  root((Análisis de Riesgos y Monte Carlo))
    Categorías de Riesgo
      Costo (sobrecostos)
      Tiempo (retrasos de cronograma)
      Rendimiento (menores beneficios/calidad)
    Proceso de 5 Pasos (ISO 31000 / PMBOK)
      1. Identificación (Comercial, Técnico, Operativo, Financiero, Externo)
      2. Evaluación (Probabilidad 1-5 × Impacto 1-5)
      3. Priorización (Matriz de Riesgos P × I)
      4. Respuesta (Evitar, Mitigar, Transferir, Aceptar)
      5. Seguimiento y Control (Indicadores + Señales de alerta)
    Simulación de Monte Carlo
      Distribuciones: Normal, Uniforme, Triangular, Exponencial
      Aleatorios: LCG / Mersenne Twister vs TRNG
      Convergencia de media muestral (μ_hat)
      Métricas: Valor esperado, Rango probable, Prob. éxito/fracaso
    Decisión Gerencial
      Aprobar / Aprobar con condiciones / Modificar alcance / Postergar
```

---

## 2. Marco Conceptual y Proceso de Análisis y Gestión de Riesgos (5 Pasos)

### 2.1 Definición y Categorías Básicas de Riesgo

El riesgo representa la posibilidad de que eventos o condiciones imprevistas impacten los objetivos del proyecto (plazos, costos y calidad):
1. **Riesgo de costo:** Posibilidad de que los costos reales excedan el presupuesto planeado.
2. **Riesgo de tiempo:** Riesgo de que el proyecto no se complete dentro del cronograma establecido, afectando lanzamiento u operatividad.
3. **Riesgo de rendimiento:** Posibilidad de que el proyecto no logre los resultados o beneficios proyectados.

### 2.2 Los 5 Pasos del Proceso (Alineado con ISO 31000:2018 y PMBOK®)

| Paso | Propósito | Regla metodológica clave en clase |
|---|---|---|
| **1. Identificación de riesgos** | Reconocer qué puede salir mal (riesgos **comerciales, técnicos, operativos, financieros y externos**) | **No confundir causa con riesgo:** el alza del combustible es la *causa*; que el costo de distribución supere lo presupuestado es el *riesgo* |
| **2. Evaluación de probabilidad e impacto** | Estimar ocurrencia ($P$: $1=\text{muy baja}$ a $5=\text{muy alta}$) y magnitud de consecuencias ($I$: $1=\text{muy bajo}$ a $5=\text{muy alto}$) | Un riesgo de **baja probabilidad pero impacto muy alto** (ej. falla de refrigeración: $P=2, I=5$) **no debe descartarse** |
| **3. Priorización y matriz de riesgos** | Calcular nivel referencial $\text{Nivel} = P \times I$ y clasificar en **Alto** (atención prioritaria), **Medio** (seguimiento/preventivo) o **Bajo** (monitoreo) | Considerar tanto el puntaje $P \times I$ como la naturaleza crítica de las consecuencias |
| **4. Respuesta y tratamiento** | Definir estrategia: **Evitar** (eliminar causa), **Mitigar** (reducir $P$ o $I$), **Transferir** (seguro o contrato) o **Aceptar** (reservas/contingencia) | Evaluar siempre si el **costo de la medida** se justifica frente a las consecuencias que busca evitar o reducir |
| **5. Seguimiento y control** | Monitorear evolución de $P/I$, detectar nuevos riesgos, verificar medidas y activar contingencias | Definir **indicador de seguimiento**, **señal de alerta**, **responsable** y **acción correctiva** si se deteriora |

#### Matriz Desarrollada del Caso *Distribuciones Médicas del Pacífico S.A.C.* (Diapositivas 15–19)

| Situación / Causa | Riesgo asociado | Objetivo afectado | $P$ | $I$ | $P \times I$ | Estrategia y medida propuesta | Indicador y señal de alerta |
|---|---|---|---|---|---|---|---|
| Clientes aún no firman contratos | Demanda inferior a la proyectada | Ingresos y rentabilidad | $4$ | $5$ | **$20$ (Alto)** | **Mitigar:** Validar demanda y asegurar compromisos comerciales antes de ampliar capacidad | Pedidos reales vs. proyectados / Ventas bajo meta varios periodos |
| Plazos variables del proveedor de refrigeración ($+30\text{–}60$ días) | Retraso en implementación | Cronograma y puesta en marcha | $3$ | $4$ | **$12$ (Alto)** | **Mitigar:** Hitos de entrega, penalidades contractuales y proveedores alternativos | Avance real vs. cronograma / Incumplimiento de fechas |
| Variaciones del precio del combustible | Aumento del costo de distribución | Costos operativos | $4$ | $3$ | **$12$ (Alto)** | **Mitigar:** Tarifas logísticas con cláusulas de revisión y rutas eficientes | Costo transporte por entrega / Alza sostenida del unitario |
| Falla del sistema de refrigeración | Pérdida de productos sensibles | Continuidad operativa y calidad | $2$ | $5$ | **$10$ (Alto)** | **Mitigar + Transferir parcialmente:** Mantenimiento preventivo, alarmas y seguro | Incidentes y desviaciones de T° / Alarmas recurrentes o cortes |

---

## 3. Fundamentos Matemáticos y Estadísticos de Monte Carlo

### 3.1 Distribuciones de Probabilidad Utilizadas en Proyectos

| Distribución | Función de densidad / Definición | Aplicación típica en proyectos |
|---|---|---|
| **Normal (Gaussiana)** | $f(x) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$ | Costos promedio de insumos, demanda consolidada, errores de medición |
| **Uniforme continua** | $f(x) = \frac{1}{b - a}$ para $x \in [a, b]$ | Plazos de entrega dentro de un rango equiprobable sin valor central definido |
| **Triangular** | Definida por mínimo ($a$), valor más probable ($c$) y máximo ($b$) | Demanda de nuevo producto, insumos o duraciones con rango conocido ($\text{mín } \$8$, $\text{más probable } \$10$, $\text{máx } \$12$) |
| **Exponencial** | $f(x) = \lambda \exp(-\lambda x)$ | Tiempo entre eventos en un proceso de Poisson (ej. tiempo hasta fallo de un equipo) |

### 3.2 Generadores de Números Aleatorios y Convergencia

- **Pseudoaleatorios (PRNG):** Algoritmos deterministas rápidos reproducibles en computadora como **Generador Congruencial Lineal (LCG)** y **Mersenne Twister**.
- **Aleatorios verdaderos (TRNG):** Basados en procesos físicos (ruido térmico, desintegración radiactiva), menos comunes por costo y complejidad.
- **Estimación de la media muestral tras $N$ iteraciones:**

$$
\hat{\mu} = \frac{1}{N} \sum_{i=1}^{N} X_i
$$

---

## 4. Pasos para Aplicar Monte Carlo y Toma de Decisiones (Diapositivas 30–37)

1. **Definir variables y suposiciones:** Identificar variables inciertas clave, asignar distribución (Normal, Triangular o Uniforme) y documentar todas las suposiciones.
2. **Ejecutar la simulación:** Correr miles de iteraciones (Excel o software especializado de riesgos) generando una distribución de posibles salidas.
3. **Interpretar los resultados:**
   - **Valor esperado (promedio):** Estimación central del costo, ingreso o $VAN$.
   - **Rango probable / variabilidad:** Amplitud entre percentiles (ej. presupuesto esperado $\$1{,}000{,}000$ con **$90\%$ de probabilidad** entre $\$900{,}000$ y $\$1{,}100{,}000$). Un rango amplio indica alta incertidumbre.
   - **Probabilidad de éxito o fracaso (extremos):** Probabilidad de superar un límite de costo (ej. $20\%$ de exceder un umbral en insumo triangular $\$8/\$10/\$12$) o probabilidad de $VAN < 0$.

**Cuatro decisiones gerenciales habilitadas por Monte Carlo:**
- **Aprobación o replanteamiento del proyecto** según la probabilidad de rentabilidad dentro de una tolerancia al riesgo aceptable.
- **Ajuste de presupuesto** incorporando margen/reserva de contingencia cuando los costos muestran alta dispersión.
- **Modificación del alcance o ejecución por fases** si la incertidumbre en tiempos o costos excede lo manejable.
- **Refuerzo de estrategias de mitigación** sobre las variables más críticas (ej. contratos a precio fijo, proveedores alternos o financiamiento de respaldo).

---

## 5. Caso Integrador de Clase y Entregables Esperados (Diapositivas 39–44)

En la parte final de la sesión actualizada, el caso *Distribuciones Médicas del Pacífico S.A.C.* integra los 5 pasos cualitativos con el análisis cuantitativo de Monte Carlo (ej. presupuesto esperado con $28\%$ de probabilidad de superar el monto aprobado) para responder ante la gerencia:

- **Pregunta de decisión:** *¿Recomendarían aprobar el proyecto tal como está planteado, aprobarlo con condiciones, modificarlo o postergar la decisión?*
- **Cinco productos esperados del análisis de riesgos en un proyecto de inversión:**
  1. Matriz de identificación y evaluación de riesgos ($P$ e $I$).
  2. Priorización de los riesgos más importantes ($P \times I$ y criticidad).
  3. Propuestas de tratamiento justificadas (costo vs. reducción de exposición).
  4. Indicadores y señales de alerta para seguimiento y control.
  5. Recomendación final sustentada en los riesgos, sus medidas, los resultados de Monte Carlo y las condiciones de protección exigidas.

---

## 6. Referencia Histórica Complementaria: Caso Excel *Cantidad Óptima de Pedido* (Versión Inicial `36` Diapositivas)

> *Nota:* La versión anterior del material (`SEM17_SESION33_ForEvalProyectos.pdf`, `36` diapositivas) incluía los **7 riesgos más comunes** (*escasez de recursos, contratiempos operativos, bajo desempeño, falta de claridad, scope creep, costos elevados y factor tiempo*), capturas de **Risk Simulator** (Histograma, Curva S y Gráfico Tornado) y un caso práctico en Excel de inventario semanal con Monte Carlo. Se conserva el resumen numérico como referencia técnica útil para modelado en hoja de cálculo:

- **Parámetros:** Costo de compra $\$45$/u, valor de rescate $\$25$/u, penalidad por faltante $\$15$/u.
- **Tabla de precio discreto y demanda Normal condicional:**

| Precio de Venta ($\$$) | Probabilidad ($p$) | Intervalo aleatorio | Demanda Media ($\mu$) | Desviación ($\sigma$) |
|---|---|---|---|---|
| $\$70$ | $0.15$ | $[0.00, 0.15)$ | $380\text{ u}$ | $55$ |
| $\$72$ | $0.35$ | $[0.15, 0.50)$ | $420\text{ u}$ | $65$ |
| $\$75$ | $0.25$ | $[0.50, 0.75)$ | $430\text{ u}$ | $70$ |
| $\$77$ | $0.15$ | $[0.75, 0.90)$ | $400\text{ u}$ | $65$ |
| $\$80$ | $0.10$ | $[0.90, 1.00]$ | $350\text{ u}$ | $55$ |

- **Fórmula clave de Excel por iteración:** $D = \text{ENTERO}(\text{INV.NORM}(\text{ALEATORIO}(); \mu; \sigma))$. Al simular pedidos $Q \in [350, 450]$, el beneficio esperado semanal crece desde $\$8{,}814.84$ ($Q=350$) hasta **$\$10{,}226.42$ en $Q=450$**.
