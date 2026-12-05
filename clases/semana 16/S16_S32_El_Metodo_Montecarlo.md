# Semana 16 – Sesión 32: El Método de Montecarlo y Planificación Temporal (Carta Gantt)

> **Curso:** Formulación y Evaluación de Proyectos (`100000TV19` – Sección `37263`)  
> **Unidad:** Unidad 4 – Análisis de Riesgos e Incertidumbre en el Proyecto  
> **Archivo fuente vigente:** `SEM16_SES32_ForEvalProyectos.pdf` (`35` diapositivas | actualizado en UTP+class el `2026-11-26 18:09:07`, reemplaza la versión inicial de `30` diapositivas)  
> **Recursos enlazados en diapositivas:** QR *"10 mejores programas gratuitos de diagramas de Gantt para la gestión de proyectos"* (`https://www.larksuite.com/es_mx/blog/free-gantt-chart-software`) y video práctico de Gustavo Vinueza (EALDE): *Introducción a la Simulación Monte Carlo con Proyectos en MS Project* (`https://www.youtube.com/watch?v=aGQBW2D35R8`).

---

## 1. Propósito de la Sesión y Analogía Motivadora

- **Logro:** Al finalizar la sesión, el estudiante conocerá el **método de simulación Montecarlo** para analizar escenarios de riesgo en proyectos, considerando la variabilidad de variables clave y su impacto en los resultados financieros.
- **Analogía motivadora — *Dr. Strange* en *Avengers: Infinity War*:** Explora **$14{,}000{,}605$ futuros posibles** antes de actuar para saber cuántos culminan en victoria (solo uno). En proyectos, pasar de datos fijos determinísticos (un solo flujo de caja) a **miles de iteraciones probabilísticas** permite cuantificar la probabilidad real de cumplir el resultado esperado.
- **De evaluación determinística a evaluación probabilística:**

| Enfoque | Qué utiliza | Resultado | Limitación / Valor agregado |
|---|---|---|---|
| **Evaluación determinística** | Estimaciones puntuales fijas de demanda, precio de venta y costos | **$1$ único $VAN$** (y una sola $TIR$) | Supone que nada cambia durante la ejecución y operación |
| **Evaluación probabilística (Montecarlo)** | Distribuciones estadísticas sobre variables inciertas y eventos discretos | **Múltiples $VAN$** (distribución completa de resultados) | Muestra cómo la incertidumbre modifica la viabilidad y el riesgo de pérdida |

```mermaid
mindmap
  root((Simulación de Montecarlo y Gantt))
    Base Previa: Carta Gantt y CPM
      Fases, actividades, duración y dependencias
      Ruta crítica (CPM) y holgura de actividades
      Responsables e hitos del proyecto
    Fundamentos Estadísticos
      Probabilidad y variables aleatorias
      Distribuciones: Uniforme, Triangular y Normal
      Números aleatorios (0-100 / 0-1)
      Media, desviación estándar y varianza
    Variables Inciertas y Riesgos
      Variables continuas: Demanda, Precio, Costos, Inversión, Plazo
      Riesgos discretos: probabilidad p × impacto (ej. 15% × US$1,000 y +1 día)
    Proceso de 6 Pasos
      1. Asignar distribuciones a tareas y riesgos
      2. Generar números aleatorios
      3. Repetir >= 1,000 simulaciones
      4. Graficar frecuencias (Pareto / Histograma)
      5. Estimar probabilidad de cumplir plazos/presupuesto
      6. Replantear si no cumple nivel de confianza
```

---

## 2. Repaso Requerido: Carta Gantt, Planificación, Finanzas y Riesgos

### 2.1 Cuadros de Repaso de Planificación y Control (Carta Gantt)

| Bloque | Conceptos clave repasados en diapositivas | Por qué son indispensables antes de simular |
|---|---|---|
| **Planificación** | Fases del proyecto, actividades y tareas, duración estimada, dependencias/precedencias | Definen qué tareas van al cronograma y cómo propagan retrasos en cascada |
| **Organización y recursos** | Recursos humanos/materiales, responsables por actividad, hitos clave | Permiten asociar costos e impactos por recurso asignado y validar hitos |
| **Herramientas visuales y control** | Cronograma, ejes de tiempo, diagramas de barras, **Ruta Crítica (CPM)**, **holguras**, actualización continua | Solo los retrasos en la **ruta crítica** (holgura $= 0$) retrasan directamente el hito final |

### 2.2 Fundamentos Estadísticos, Financieros y de Riesgo Repasados

| Área | Conceptos integrados a la simulación |
|---|---|
| **Matemática y estadística** | Probabilidad; distribuciones (**uniforme, triangular, normal**); media, varianza, desviación estándar; variables aleatorias y generación de números aleatorios |
| **Finanzas del proyecto** | $VAN$ y $TIR$ bajo incertidumbre; flujo de caja proyectado base; costos fijos vs. variables modelados estocásticamente; horizonte temporal |
| **Gestión de riesgos** | Riesgo e incertidumbre cuantificados; comparación de escenarios (pesimista, base, optimista) y toma de decisiones con mejor base probabilística |

---

## 3. Selección de Variables y Funcionamiento Paso a Paso

### 3.1 Qué Variables Incorporar en una Simulación

No todas las variables de un proyecto necesitan simularse; deben seleccionarse aquellas que cumplen tres criterios: **(1) presentan variabilidad o incertidumbre**, **(2) tienen un impacto relevante en los resultados del proyecto**, y **(3) disponen de información o supuestos razonables para estimar su comportamiento**.

| Variable incierta | Ejemplo en un proyecto | Efecto financiero |
|---|---|---|
| **Demanda** | Unidades que se espera vender | Modifica los ingresos |
| **Precio de venta** | Precio que aceptará el mercado | Modifica los ingresos |
| **Costo de insumos** | Precio de materias primas | Modifica los costos |
| **Inversión inicial** | Costo de adquisición e instalación | Modifica el desembolso inicial |
| **Tiempo de ejecución** | Duración de implementación | Puede retrasar los ingresos y generar costos adicionales |

### 3.2 Dos Fuentes de Comportamiento No Determinista

1. **Las Tareas (variabilidad continua):** Cada actividad o variable tiene un valor medio y una dispersión definida por una función estadística (p. ej. **triangular** $\min / \text{más probable} / \max$, **normal** o **uniforme**).
2. **Los Riesgos Discretos (eventos):** Poseen una probabilidad de ocurrencia $p$ y un impacto cuantificado en costo y tiempo.
   - *Ejemplo numérico de clase:* Riesgo con **probabilidad de ocurrencia del $15\%$** e impacto de **$+\text{US\$ } 1{,}000$ y $+1\text{ día}$**. En el $15\%$ de las iteraciones simuladas se activa dicho sobrecosto y retraso; en el $85\%$ restante no ocurre.

### 3.3 Los 6 Pasos de Ejecución (con $\ge 1{,}000$ iteraciones)

```mermaid
flowchart TB
    P1["1. Asignar distribuciones estadísticas<br/>a tareas inciertas y riesgos"] --> P2["2. Generar números aleatorios (0–100)<br/>para simular valores en cada corrida"]
    P2 --> P3["3. Repetir la simulación > 1,000 veces<br/>(vía computador / Excel / software)"]
    P3 --> P4["4. Representar salidas en gráfico de frecuencias<br/>(Histograma / Pareto)"]
    P4 --> P5["5. Estimar probabilidad de cumplir<br/>con plazos y presupuestos definidos"]
    P5 --> P6{"¿Cumple nivel de<br/>confianza exigido?"}
    P6 -- Sí --> OK["Aprobar planificación"]
    P6 -- No --> Re["6. Ajustar alcance, holguras<br/>o reservas de contingencia"]
```

---

## 4. Aplicación Numérica Completa: *Evaluación de una Nueva Línea de Producción* (Diapositivas 27–30)

Una empresa manufacturera evalúa implementar una nueva línea de producción con los siguientes parámetros base y variables inciertas con **distribución triangular**:

| Parámetro fijo del proyecto | Valor |
|---|---|
| **Inversión inicial** | $\text{S/ } 350{,}000$ |
| **Horizonte de evaluación** | $5\text{ años}$ |
| **Tasa de descuento** | $10\%$ |
| **Costos fijos anuales** | $\text{S/ } 65{,}000$ |

| Variable incierta (Triangular) | Mínimo | Más probable | Máximo |
|---|---|---|---|
| **Demanda anual (unidades)** | $17{,}000$ | $20{,}000$ | $23{,}000$ |
| **Precio de venta unitario** | $\text{S/ } 18$ | $\text{S/ } 20$ | $\text{S/ } 22$ |
| **Costo variable unitario** | $\text{S/ } 10$ | $\text{S/ } 11$ | $\text{S/ } 12$ |

- **Evaluación determinística (valores más probables):** $VAN \approx \mathbf{\text{S/ } 85{,}940}$.
  *(Nota de verificación matemática: flujo anual constante $= [20{,}000 \times (20 - 11)] - 65{,}000 = \text{S/ } 115{,}000$; $VP\text{ al } 10\%\text{ a 5 años} = 115{,}000 \times 3.790787 = \text{S/ } 435{,}940.48$; menos $\text{S/ } 350{,}000 = \text{S/ } 85{,}940.48$).*
- **Ejemplo de una iteración simulada:** Con demanda $= 18{,}500\text{ u}$, precio $= \text{S/ } 19.20$ y costo variable $= \text{S/ } 11.40$, el margen anual cae a $18{,}500 \times 7.80 - 65{,}000 = \text{S/ } 79{,}300$ (y descontado 5 años al $10\%$ da $VAN \approx -\text{S/ } 49{,}391$, demostrando que una combinación desfavorable genera pérdidas aun con VAN base positivo).
- **Resultados ilustrativos con $100{,}000$ iteraciones:**

| Indicador de salida | Resultado aproximado | Interpretación |
|---|---|---|
| **VAN promedio** | $\text{S/ } 85{,}892$ | Promedio de todos los escenarios simulados |
| **VAN mediano ($P_{50}$)** | $\text{S/ } 84{,}398$ | Mitad de los escenarios queda por encima y mitad por debajo |
| **Percentil 5 ($P_5$)** | $-\text{S/ } 44{,}224$ | Aproximadamente el $5\%$ de los escenarios cae debajo de $-\text{S/ } 44{,}224$ |
| **Percentil 95 ($P_{95}$)** | $\text{S/ } 222{,}681$ | Aproximadamente el $95\%$ de los escenarios queda debajo de $\text{S/ } 222{,}681$ |
| **Probabilidad de $VAN > 0$** | **$85.0\%$** | Nivel de confianza de viabilidad bajo los supuestos del modelo |
| **Probabilidad de $VAN < 0$** | **$15.0\%$** | Exposición a destrucción de valor |

---

## 5. Aplicación al Proyecto Final del Equipo y Recursos Audiovisuales (Diapositiva 31–33)

> **Mensaje clave de cátedra:** *Montecarlo no reemplaza la evaluación financiera del proyecto; la complementa incorporando el análisis de incertidumbre.*

| Elemento del proyecto | Posible aplicación en el Informe Final |
|---|---|
| **Ingresos** | Simular variaciones en demanda y precio de venta |
| **Costos** | Simular variaciones en insumos, mano de obra y servicios |
| **Inversión** | Evaluar posibles variaciones en los costos de implementación |
| **Flujo de caja** | Construir diferentes resultados financieros según las variables simuladas |
| **VAN** | Obtener una distribución de posibles resultados |
| **Decisión** | Analizar la probabilidad de obtener un $VAN$ positivo o negativo |

**Cuatro preguntas que todo equipo debe responder para su proyecto final:**
1. ¿Cuáles son las **tres variables** de su proyecto que presentan mayor incertidumbre?
2. ¿Cómo podrían afectar esas variables los ingresos, costos y flujos de caja?
3. ¿Qué información necesitarían para establecer los rangos y distribuciones de probabilidad?
4. ¿Cómo utilizarían los resultados de la simulación para sustentar la viabilidad de su proyecto?

- **Áreas de aplicación destacadas en negocio e IA:** Presupuestos de proyecto, proyección de ventas, estimación de costos, cálculos de ROI, lanzamiento de nuevos productos y optimización de algoritmos en *Machine Learning / Deep Learning*.
- **Caso práctico en video (EALDE / Gustavo Vinueza):** Demostración paso a paso de simulación Montecarlo aplicada a un cronograma real en **Microsoft Project** (`https://www.youtube.com/watch?v=aGQBW2D35R8`).

---

## 6. Conclusiones y Actividad Final (Preguntas para Debatir)

- **Conclusión clave:** Ningún proyecto se desarrolla con certeza total. La simulación Montecarlo no predice el futuro, pero prepara al equipo mostrando cientos o miles de escenarios posibles para anticipar resultados y tomar decisiones con evidencia y menor riesgo.
1. ¿Qué aporta el análisis de **miles de escenarios** mediante simulación Montecarlo que no podría darnos una evaluación tradicional determinística con un solo flujo de caja?
2. Si tu proyecto tuviera una **alta rentabilidad esperada (media positiva)** pero mucha **variabilidad** en los resultados simulados, ¿lo seguirías ejecutando? ¿Qué factores considerarías?
